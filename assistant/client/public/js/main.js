/* Query on relative imports busts stale browser caches (parent ?v= is not inherited). */
import { apiFetch, jsonBody, paths } from "./api.js?v=20261129cr";
import {
  $,
  escapeHtml,
  setEmpty,
  renderList,
  renderMarkdown,
  hydrateMermaid,
  normalizeFrameworkPath,
  coverageClass,
  persist,
  load,
} from "./util.js?v=20261129cr";

const state = {
  sessionId: null,
  contextId: load("lemo.contextId", null),
  presentationLevel: load("lemo.presentationLevel", ""),
  lastTurn: null,
  lastGrounded: null,
  currentOutputId: null,
  confidential: load("lemo.confidential", false),
  notify: load("lemo.notify", false),
  localFeedback: load("lemo.feedback", []),
  localPins: load("lemo.pins", []),
  draftSituation: load("lemo.draftSituation", ""),
  draftId: load("lemo.draftId", null),
  /** After Discard/Restore — don't re-flash the draft banner this session */
  draftDismissed: false,
  journeyStep: null,
  scopeState: "none",
  evidenceBound: false,
  passageBasePath: "",
  /** Optional backward navigation override: await | scope | generate | review */
  uiFlow: null,
  /** Labels shown in the centre confirm card */
  scopeAreas: [],
};

const FLOW_ORDER = ["await", "scope", "generate", "review"];
const FLOW_LABELS = {
  await: "Start",
  scope: "Scope",
  generate: "Generate",
  review: "Result",
};

const STORAGE_DRAFT_KEY = "lemo.draftSituation";
const STORAGE_DRAFT_LOCAL_AT = "lemo.draftLocalUpdatedAt";
const STORAGE_DRAFT_MIRROR = "lemo.draftServerMirror";

let draftSaveTimer = null;
let activeEventSource = null;

function missingMessage(feature) {
  return `Not available on this server yet (${feature}). UI is ready when the route ships.`;
}

function draftTextFromRecord(row) {
  if (!row) return "";
  if (typeof row.text === "string") return row.text;
  let payload = row.payload;
  if (typeof payload === "string") {
    try {
      payload = JSON.parse(payload);
    } catch {
      payload = null;
    }
  }
  if (!payload && row.payload_json) {
    try {
      payload = JSON.parse(row.payload_json);
    } catch {
      payload = null;
    }
  }
  if (payload && typeof payload === "object") {
    return payload.text || payload.situation || "";
  }
  return "";
}

function ensureTurnProgressEl() {
  let el = $("turn-progress");
  if (!el) {
    el = document.createElement("p");
    el.id = "turn-progress";
    el.className = "lemo-muted lemo-pane-hint";
    el.setAttribute("role", "status");
    el.hidden = true;
    $("situation-form")?.insertBefore(el, $("situation-form").firstChild);
  }
  return el;
}

const TURN_PHASE_LABELS = {
  retrieving: "Retrieving framework context…",
  grounding: "Grounding answer…",
  synthesizing: "Synthesizing deliverable…",
  validating: "Validating output…",
  done: "Done.",
};

let localProgressTimers = [];

function setLocalTurnProgress(phase) {
  const progressEl = ensureTurnProgressEl();
  const label = TURN_PHASE_LABELS[phase] || phase;
  progressEl.hidden = false;
  progressEl.textContent = label;
}

function beginLocalTurnProgress(phases = ["retrieving", "grounding"]) {
  localProgressTimers.forEach((t) => clearTimeout(t));
  localProgressTimers = [];
  setLocalTurnProgress(phases[0]);
  phases.slice(1).forEach((phase, idx) => {
        localProgressTimers.push(
          window.setTimeout(() => setLocalTurnProgress(phase), 180 * (idx + 1))
        );
      });
}

function clearLocalTurnProgressTimers() {
  localProgressTimers.forEach((t) => clearTimeout(t));
  localProgressTimers = [];
}

function closeTurnProgressStream() {
  if (activeEventSource) {
    activeEventSource.close();
    activeEventSource = null;
  }
  clearLocalTurnProgressTimers();
  const el = $("turn-progress");
  if (el) {
    el.hidden = true;
    el.textContent = "";
  }
}

async function consumeFusedMessageStream(response) {
  const reader = response.body?.getReader();
  if (!reader) return { ok: false, missing: false, status: 0, data: null };
  const decoder = new TextDecoder();
  let buf = "";
  let finalTurn = null;
  let errPayload = null;
  while (true) {
    const { done, value } = await reader.read();
    if (done) break;
    buf += decoder.decode(value, { stream: true });
    const parts = buf.split("\n\n");
    buf = parts.pop() || "";
    for (const block of parts) {
      if (!block.trim()) continue;
      let eventName = "message";
      let dataLine = "";
      for (const line of block.split("\n")) {
        if (line.startsWith("event:")) eventName = line.slice(6).trim();
        else if (line.startsWith("data:")) dataLine += line.slice(5).trim();
      }
      if (!dataLine) continue;
      try {
        const data = JSON.parse(dataLine);
        if (eventName === "status" && data.phase) {
          setLocalTurnProgress(data.phase);
        } else if (eventName === "final") {
          finalTurn = data;
        } else if (eventName === "error") {
          errPayload = data;
        }
      } catch {
        /* ignore malformed SSE chunk */
      }
    }
  }
  if (finalTurn) {
    return { ok: true, status: 200, data: finalTurn, missing: false };
  }
  if (errPayload) {
    return {
      ok: false,
      status: 400,
      data: errPayload,
      missing: false,
    };
  }
  return { ok: false, status: 502, data: { message: "stream_ended_without_final" } };
}

async function postTurnMessage(sessionId, body) {
  const phaseList = ["retrieving", "grounding"];
  beginLocalTurnProgress(phaseList);
  try {
    const res = await fetch(`${paths.messages(sessionId)}?stream=1`, {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
        Accept: "text/event-stream",
      },
      body: jsonBody(body),
    });
    const ctype = res.headers.get("content-type") || "";
    if (res.ok && ctype.includes("text/event-stream")) {
      return consumeFusedMessageStream(res);
    }
  } catch {
    /* fused stream optional — fall back below */
  }
  openOptionalProgressStream(sessionId, { flow: "turn" });
  return apiFetch(paths.messages(sessionId), {
    method: "POST",
    body: jsonBody(body),
  });
}

function openOptionalProgressStream(sessionId, { flow = "turn" } = {}) {
  const progressEl = ensureTurnProgressEl();
  closeTurnProgressStream();
  const phaseList =
    flow === "generate" ? ["retrieving", "grounding", "synthesizing", "validating"] : ["retrieving", "grounding"];
  beginLocalTurnProgress(phaseList);
  try {
    const qs = new URLSearchParams({ simulate_turn: "0", flow });
    const es = new EventSource(`${paths.sessionEvents(sessionId)}?${qs}`);
    activeEventSource = es;
    es.onmessage = (ev) => {
      try {
        const data = JSON.parse(ev.data);
        const phase = data.phase;
        if (phase && TURN_PHASE_LABELS[phase]) {
          setLocalTurnProgress(phase);
          return;
        }
        const msg = data.message || data.status || data.event;
        if (msg) {
          progressEl.hidden = false;
          progressEl.textContent = String(msg);
        }
      } catch {
        if (ev.data) {
          progressEl.hidden = false;
          progressEl.textContent = ev.data;
        }
      }
    };
    es.onerror = () => closeTurnProgressStream();
  } catch {
    /* SSE optional */
  }
}

function formatDiffToHtml(diff) {
  if (typeof diff === "string") {
    return `<pre class="lemo-code-block">${escapeHtml(diff)}</pre>`;
  }
  if (Array.isArray(diff)) {
    return `<ul class="lemo-list">${diff
      .map((item) => {
        if (typeof item === "string") {
          return `<li>${escapeHtml(item)}</li>`;
        }
        const label = item.section || item.field || item.path || "change";
        const kind = item.kind || item.type || "";
        const detail =
          item.before != null || item.after != null
            ? `${item.before ?? "—"} → ${item.after ?? "—"}`
            : item.summary || item.detail || JSON.stringify(item);
        return `<li><strong>${escapeHtml(String(label))}</strong>${
          kind
            ? ` <span class="lemo-badge lemo-badge-inferred">${escapeHtml(String(kind))}</span>`
            : ""
        }<div class="lemo-muted">${escapeHtml(String(detail))}</div></li>`;
      })
      .join("")}</ul>`;
  }
  if (diff && typeof diff === "object") {
    return Object.entries(diff)
      .map(
        ([key, val]) =>
          `<div class="lemo-memory-pair"><span class="lemo-memory-label">${escapeHtml(
            key
          )}</span><span class="lemo-memory-value">${
            typeof val === "object" ? formatDiffToHtml(val) : escapeHtml(String(val))
          }</span></div>`
      )
      .join("");
  }
  return escapeHtml(String(diff));
}

function renderCompareResult(data) {
  const host = $("compare-result");
  if (!host) return;
  if (!data) {
    host.textContent = "";
    return;
  }
  const diff = data.diff ?? data.comparison?.diff;
  if (diff != null) {
    host.innerHTML = formatDiffToHtml(diff);
    return;
  }
  host.textContent = JSON.stringify(data, null, 2);
}

function setArtefactExportStatus(message) {
  let el = $("artefact-export-status");
  if (!el) {
    el = document.createElement("p");
    el.id = "artefact-export-status";
    el.className = "lemo-muted lemo-pane-hint";
    el.setAttribute("role", "status");
    $("artefact-export-pdf")?.parentElement?.appendChild(el);
  }
  el.textContent = message;
}

function openOptionalTool(sectionId) {
  const more = $("sec-more-tools");
  if (more) more.open = true;
  const sec = $(sectionId);
  if (sec) sec.open = true;
}

function showSkillSteps(steps, summary) {
  if (!Array.isArray(steps) || !steps.length) return;
  const list = $("spine-list");
  openOptionalTool("sec-spine");
  if (list) {
    renderList(
      list,
      steps,
      (li, s) => {
        const title = s.label || s.title || s.name || s.id || s.effect || "Step";
        const detail = s.description || s.text || s.instruction || s.path || "";
        li.innerHTML = `<strong>${escapeHtml(title)}</strong>${
          detail ? `<div class="lemo-muted">${escapeHtml(detail)}</div>` : ""
        }`;
      },
      ""
    );
  }
  const status = $("skill-microflow-status");
  if (status) {
    status.textContent = summary || `Skill micro-flow — ${steps.length} step(s) done.`;
  }
  let toast = $("skill-toast");
  if (!toast) {
    toast = document.createElement("div");
    toast.id = "skill-toast";
    toast.className = "lemo-banner lemo-banner-draft";
    toast.setAttribute("role", "status");
    $("spine-list")?.parentElement?.insertBefore(toast, $("spine-list"));
  }
  toast.hidden = false;
  toast.textContent = summary || `Skill flow — ${steps.length} step(s) listed in spine.`;
  window.setTimeout(() => {
    toast.hidden = true;
  }, 8000);
}

function setJourneyAdvanceEnabled(enabled, reason) {
  const btn = $("journey-advance");
  if (!btn) return;
  btn.disabled = !enabled;
  if (!enabled && reason) btn.title = reason;
  else btn.removeAttribute("title");
}

function scopeConfirmed(scopeState) {
  return ["accepted", "narrowed", "broadened"].includes(
    scopeState || state.scopeState || ""
  );
}

function setJourneyStatus(data, fallbackPhase) {
  const status = $("journey-status");
  if (!status) return;
  const code = data?.code || data?.blocked?.code;
  const blockedCodes = new Set([
    "scope_unconfirmed",
    "situation_required",
    "generate_required",
    "evidence_required",
    "orient_required",
  ]);
  if (data?.blocked || blockedCodes.has(code)) {
    const defaults = {
      situation_required: "Enter a situation before Advance — or skip=situation.",
      generate_required: "Generate a deliverable (or refuse) before review — or skip=generate.",
      evidence_required: "Bind a local repo path — or skip=evidence.",
      orient_required: "Open the orientation map — or skip=orient.",
      scope_unconfirmed: "Confirm scope (Accept / Narrow / Broaden) before Advance — or use Skip scope.",
    };
    status.textContent = data?.message || defaults[code] || defaults.scope_unconfirmed;
    const skip = $("journey-skip-scope");
    const skipMap = {
      situation_required: "situation",
      generate_required: "generate",
      evidence_required: "evidence",
      orient_required: "orient",
      scope_unconfirmed: "scope",
    };
    if (skip) {
      skip.hidden = false;
      const sk = skipMap[code] || "scope";
      skip.textContent = `Skip ${sk}`;
      skip.dataset.skip = sk;
    }
    setJourneyAdvanceEnabled(false, status.textContent);
    return;
  }
  const phase = data?.phase || fallbackPhase || "—";
  const stepTitle = data?.step_title || data?.step || "—";
  const hint = data?.entry_hint ? ` — ${data.entry_hint}` : "";
  status.textContent = `Phase ${phase}: ${stepTitle}${hint}`;
  state.journeyStep = data?.step || state.journeyStep;
  if (data?.step === "generate" || data?.step === "review") {
    const gen = $("sec-generate");
    if (gen) gen.open = true;
  }
  if (data?.step === "orient") {
    const map = $("sec-map");
    if (map) map.open = true;
  }
  const skip = $("journey-skip-scope");
  const skippable = ["scope", "situation", "generate", "evidence", "orient"];
  if (skippable.includes(data?.step)) {
    if (skip) {
      skip.hidden = false;
      skip.textContent = `Skip ${data.step}`;
      skip.dataset.skip = data.step;
    }
  } else if (skip) {
    skip.hidden = true;
  }
  const blockedScope = data?.step === "scope" && !scopeConfirmed(state.scopeState);
  setJourneyAdvanceEnabled(!blockedScope, blockedScope ? "Confirm scope first" : "");
}

function presentationLabel() {
  return state.presentationLevel || "inherit";
}

async function pushDraftToServer() {
  const situation = $("situation");
  if (!situation) return;
  const text = situation.value;
  if (!text.trim()) return;
  const now = new Date().toISOString();
  persist(STORAGE_DRAFT_KEY, text);
  persist(STORAGE_DRAFT_LOCAL_AT, now);
  state.draftSituation = text;
  try {
    const sid = state.sessionId || (await ensureSession());
    if (!state.draftId) {
      state.draftId =
        typeof crypto !== "undefined" && crypto.randomUUID
          ? crypto.randomUUID()
          : `draft-${Date.now()}`;
      persist("lemo.draftId", state.draftId);
    }
    const res = await apiFetch(paths.drafts, {
      method: "POST",
      body: jsonBody({ id: state.draftId, session_id: sid, text }),
    });
    if (res.ok) {
      const serverAt = res.data?.updated_at || now;
      persist("lemo.draftServerUpdatedAt", serverAt);
      persist(
        STORAGE_DRAFT_MIRROR,
        JSON.stringify({ text, updated_at: serverAt, session_id: sid })
      );
    }
  } catch {
    /* localStorage fallback */
  }
}

async function clearServerDraft() {
  persist(STORAGE_DRAFT_KEY, "");
  persist(STORAGE_DRAFT_LOCAL_AT, "");
  persist(STORAGE_DRAFT_MIRROR, "");
  state.draftSituation = "";
  try {
    const sid = state.sessionId ?? (await ensureSession());
    await apiFetch(paths.drafts, {
      method: "POST",
      body: jsonBody({
        id: state.draftId || undefined,
        session_id: sid,
        text: "",
      }),
    });
  } catch {
    /* offline */
  }
}

async function reconcileDraftsOnLoad() {
  const local = load(STORAGE_DRAFT_KEY, "");
  const localAt = load(STORAGE_DRAFT_LOCAL_AT, "");
  const res = await apiFetch(paths.drafts);
  if (!res.ok) {
    if (local.trim()) showDraftBanner("local");
    return;
  }
  const rows = res.data?.drafts || [];
  let serverRow = null;
  if (state.sessionId) {
    serverRow = rows.find((r) => r.session_id === state.sessionId);
  }
  if (!serverRow && rows.length) serverRow = rows[0];
  let serverText = draftTextFromRecord(serverRow);
  const serverAt = serverRow?.updated_at || "";
  if (!serverText.trim() && serverAt) {
    try {
      const mirror = JSON.parse(load(STORAGE_DRAFT_MIRROR, "{}") || "{}");
      if (mirror.updated_at === serverAt && mirror.text) {
        serverText = mirror.text;
      }
    } catch {
      /* ignore */
    }
  }
  const serverNewer = Boolean(serverAt && (!localAt || serverAt > localAt));
  if (serverText.trim() && (serverNewer || !local.trim())) {
    persist(STORAGE_DRAFT_KEY, serverText);
    persist(STORAGE_DRAFT_LOCAL_AT, serverAt || localAt);
    state.draftSituation = serverText;
    showDraftBanner("server");
  } else if (local.trim()) {
    showDraftBanner("local");
  }
}

function showDraftBanner(source) {
  if (state.draftDismissed) return;
  const draft = load(STORAGE_DRAFT_KEY, "");
  if (!draft.trim()) return;
  // Never compete with an active workspace / chat-first flow.
  if (hasStartedWork() || document.body.classList.contains("lemo-workspace-open")) {
    return;
  }
  const banner = $("draft-banner");
  const textEl = $("draft-banner-text");
  if (!banner || !textEl) return;
  const where =
    source === "server" ? "on the server (also cached locally)" : "locally";
  textEl.textContent = `Saved draft available ${where}. Restore to continue, or Discard.`;
  banner.hidden = false;
}

async function startJourneyPhase(phase) {
  openOptionalTool("sec-journeys");
  const res = await apiFetch(paths.journeyPhaseStart(phase), {
    method: "POST",
    body: jsonBody({ session_id: state.sessionId }),
  });
  if (res.missing) {
    alert(missingMessage(`journey phase ${phase} start`));
    return;
  }
  if (!res.ok) {
    alert(res.data?.message || res.data?.error || "Journey start failed");
    return;
  }
  revealWorkspace();
  setJourneyStatus(res.data, phase);
  if (res.data?.session_id) await loadSession(res.data.session_id);
  else await refreshJourneys();
  $("situation")?.focus();
}

function coverageLabel(status) {
  const s = String(status || "").trim().toLowerCase();
  if (s === "covered") return "Grounded";
  if (s === "partial") return "Partial";
  if (s === "abstain") return "Limited";
  return status || "";
}

function setCoverageBadge(status) {
  const el = $("coverage-badge");
  if (!el) return;
  const s = (status || "").trim();
  if (!s) {
    el.hidden = true;
    el.textContent = "";
    return;
  }
  el.hidden = false;
  el.className = `lemo-badge ${coverageClass(s)}`;
  el.textContent = coverageLabel(s);
  el.setAttribute("aria-label", `Coverage: ${coverageLabel(s)}`);
}

function appendMessage(role, text, coverage) {
  const messagesEl = $("messages");
  if (!messagesEl) return;
  const wrap = document.createElement("article");
  wrap.className = `lemo-msg lemo-msg-${role}`;
  // Keep coverage off the chat bubble — it lives on the result toolbar.
  void coverage;
  const body = document.createElement("div");
  body.className = "lemo-msg-body";
  if (role === "assistant") {
    body.innerHTML = renderMarkdown(text);
    hydrateMermaid(body);
    wirePassageLinks(body, state.passageBasePath || "");
  } else {
    body.textContent = text;
  }
  wrap.appendChild(body);
  messagesEl.appendChild(wrap);
  messagesEl.scrollTop = messagesEl.scrollHeight;
}

function wirePassageLinks(root, basePath = "") {
  if (!root) return;
  root.querySelectorAll("[data-passage]").forEach((el) => {
    if (el.dataset.wired === "1") return;
    el.dataset.wired = "1";
    el.addEventListener("click", (e) => {
      e.preventDefault();
      const raw = el.getAttribute("data-passage") || "";
      const norm = normalizeFrameworkPath(raw, basePath || state.passageBasePath || "");
      if (norm.kind === "external") {
        window.open(norm.href, "_blank", "noopener,noreferrer");
        return;
      }
      if (norm.kind === "passage" && norm.path) openPassage(norm.path);
    });
  });
  wireBindRepoLinks(root);
}

function wireBindRepoLinks(root) {
  if (!root) return;
  root.querySelectorAll("[data-bind-repo]").forEach((el) => {
    if (el.dataset.wired === "1") return;
    el.dataset.wired = "1";
    el.addEventListener("click", (e) => {
      e.preventDefault();
      openRailPanel("repo");
      $("repo-path")?.focus();
    });
  });
}

function hasStartedWork() {
  const messages = $("messages");
  const hasMessages = Boolean(messages && messages.children.length > 0);
  // Unrecovered localStorage drafts must not open the empty 3-column shell.
  const liveSituation = Boolean($("situation")?.value?.trim());
  return Boolean(
    state.lastTurn ||
      state.currentOutputId ||
      (state.scopeState && state.scopeState !== "none") ||
      hasMessages ||
      liveSituation
  );
}

/** Furthest stage unlocked by session state (cannot skip ahead). */
function naturalFlow() {
  if (!hasStartedWork()) return "await";
  if (!scopeConfirmed(state.scopeState)) return "scope";
  if (!state.currentOutputId) return "generate";
  return "review";
}

/**
 * User-facing flow stages — one job at a time.
 * await → scope → generate → review
 * `state.uiFlow` allows stepping backward without wiping progress.
 */
function currentFlow() {
  const natural = naturalFlow();
  const override = state.uiFlow;
  if (!override || override === natural) return natural;
  const oi = FLOW_ORDER.indexOf(override);
  const ni = FLOW_ORDER.indexOf(natural);
  if (oi >= 0 && oi <= ni) return override;
  state.uiFlow = null;
  return natural;
}

function canVisitFlow(target) {
  const ti = FLOW_ORDER.indexOf(target);
  const ni = FLOW_ORDER.indexOf(naturalFlow());
  return ti >= 0 && ti <= ni;
}

function ensureGenerateEmpty() {
  const body = $("artefact-body");
  if (!body) return;
  const chatFirst = document.body.classList.contains("lemo-chat-first");
  body.innerHTML = `
    <div class="lemo-empty-state" id="artefact-empty">
      <p class="lemo-empty-kicker" id="artefact-empty-kicker">Result</p>
      <p class="lemo-empty-title" id="artefact-empty-title">${
        chatFirst ? "Generate from chat" : "Generate Gap analysis"
      }</p>
      <p class="lemo-muted" id="artefact-empty-copy">${
        chatFirst
          ? "Use Generate Gap analysis on the card under the messages."
          : "One click. The result opens here."
      }</p>
      <div class="lemo-inline-actions">
        <button type="button" id="artefact-empty-primary" class="lemo-btn lemo-btn-primary">${
          chatFirst ? "Show generate card" : "Generate Gap analysis"
        }</button>
        <button type="button" id="artefact-empty-outputs" class="lemo-btn lemo-btn-ghost lemo-btn-sm" hidden>History</button>
      </div>
    </div>`;
  $("artefact-empty-primary")?.addEventListener("click", (e) => {
    e.preventDefault();
    if (document.body.classList.contains("lemo-chat-first")) {
      goToFlow("generate");
      renderInlineThreadCard();
      document
        .querySelector('#scope-inline [data-inline-action="generate"]')
        ?.focus();
      return;
    }
    clearFlowOverride();
    const btn = $("deliverable-generate");
    if (btn && !btn.disabled) btn.click();
  });
  $("artefact-empty-outputs")?.addEventListener("click", (e) => {
    e.preventDefault();
    if (state.currentOutputId) {
      clearFlowOverride();
      goToFlow("review");
    } else {
      activateTab("tab-outputs");
    }
  });
}

/** Navigate to an unlocked stage. Prefer going back; forward only to natural. */
function goToFlow(target) {
  if (!canVisitFlow(target)) return;
  const natural = naturalFlow();
  state.uiFlow = target === natural ? null : target;
  if (target === "await") {
    document.body.classList.remove("lemo-workspace-open");
  } else {
    revealWorkspace();
  }
  if (target === "scope") {
    const sec = $("scope-section");
    // Chat-first: inline card owns scope UI; keep legacy section for handlers only.
    if (sec) sec.hidden = document.body.classList.contains("lemo-chat-first");
    renderInlineThreadCard();
  }
  if (target === "generate") {
    ensureGenerateEmpty();
  }
  if (target === "review" && state.currentOutputId) {
    document.body.classList.remove("lemo-review-sidebar");
    // Reload artefact into centre (generate empty may have replaced it).
    openOutput(state.currentOutputId);
    return;
  }
  syncWorkspaceStage();
}

function goBackFlow() {
  const flow = currentFlow();
  const idx = FLOW_ORDER.indexOf(flow);
  if (idx <= 0) {
    goToFlow("await");
    return;
  }
  goToFlow(FLOW_ORDER[idx - 1]);
}

function clearFlowOverride() {
  if (state.uiFlow) {
    state.uiFlow = null;
  }
}

function renderFlowCrumbs(activeFlow) {
  const host = $("guide-crumbs");
  if (!host) return;
  const natural = naturalFlow();
  const ni = FLOW_ORDER.indexOf(natural);
  // Skip "Start" once work has begun — Back already returns there.
  const ids = FLOW_ORDER.filter((id) => id !== "await" || ni === 0);
  host.innerHTML = ids
    .map((id) => {
      const i = FLOW_ORDER.indexOf(id);
      const unlocked = i <= ni;
      const current = id === activeFlow;
      const label = FLOW_LABELS[id];
      if (!unlocked) {
        return `<span class="lemo-crumb lemo-crumb-locked">${escapeHtml(label)}</span>`;
      }
      if (current) {
        return `<span class="lemo-crumb lemo-crumb-current" aria-current="step">${escapeHtml(label)}</span>`;
      }
      return `<button type="button" class="lemo-crumb lemo-crumb-link" data-flow-goto="${id}">${escapeHtml(label)}</button>`;
    })
    .join('<span class="lemo-crumb-sep" aria-hidden="true">/</span>');

  host.querySelectorAll("[data-flow-goto]").forEach((btn) => {
    btn.addEventListener("click", (e) => {
      e.preventDefault();
      goToFlow(btn.getAttribute("data-flow-goto"));
    });
  });
}

/** Keep empty 3-column chrome closed until the user actually starts. */
function syncWorkspaceStage() {
  const started = hasStartedWork();
  const flow = currentFlow();
  const natural = naturalFlow();
  const viewingPast = Boolean(state.uiFlow && state.uiFlow !== natural);

  document.body.classList.toggle("lemo-awaiting-situation", flow === "await");
  if (flow === "await") {
    document.body.classList.remove("lemo-workspace-open");
    delete document.body.dataset.flow;
  } else {
    if (!document.body.classList.contains("lemo-workspace-open")) {
      revealWorkspace();
    }
    document.body.dataset.flow = flow;
  }
  document.body.classList.toggle("lemo-flow-return", viewingPast);

  const memory = $("memory-strip");
  // Chat-first: compact memory always after start (parity matrix).
  if (memory) memory.hidden = !started && flow === "await";
  const draftBanner = $("draft-banner");
  if (draftBanner && (started || flow !== "await")) {
    draftBanner.hidden = true;
  }
  // Always suppress draft chrome once a flow is active (scope/generate/review).
  if (draftBanner && flow !== "await") draftBanner.hidden = true;
  const gen = $("sec-generate");
  if (gen) {
    if (flow === "generate") gen.open = true;
    if (flow === "scope") gen.open = false;
  }
  if (flow !== "review") {
    document.body.classList.remove("lemo-review-sidebar");
    const sideBtn = $("artefact-show-sidebar");
    if (sideBtn) sideBtn.textContent = "← Scope";
    // Scope/generate: packed chat owns the stage — never leave a ghost drawer column.
    if (
      document.body.classList.contains("lemo-chat-first") &&
      document.body.classList.contains("lemo-drawer-open") &&
      (flow === "scope" || flow === "generate")
    ) {
      closeArtefactDrawer();
    }
  }
  // Optional tools stay closed unless the operator opens them.
  const more = $("sec-more-tools");
  if (more && flow !== "review") more.open = false;
  // Keep advanced centre tabs from sticking open before review
  if (flow !== "review") {
    const active = document.querySelector(".lemo-tab[aria-selected='true']");
    if (active && active.classList.contains("lemo-flow-review")) {
      activateTab("tab-artefact");
    }
  }

  // When returning to generate with an existing result, still show a way forward.
  const empty = $("artefact-empty");
  if (empty && flow === "generate" && state.currentOutputId) {
    empty.hidden = false;
  } else if (empty && flow === "review" && state.currentOutputId) {
    empty.hidden = true;
  }

  renderInlineThreadCard();
  if (lastMemorySnapshot) renderMemoryStrip(lastMemorySnapshot);
  updateGuide();

  const hint = $("first-paint-hint");
  if (hint) hint.hidden = started || flow !== "await";
  const chatHeading = $("chat-heading");
  if (chatHeading && flow !== "await") {
    const hasMsgs = Boolean($("messages")?.children?.length);
    chatHeading.classList.toggle("lemo-chat-heading-quiet", hasMsgs);
    if (hasMsgs) chatHeading.textContent = "Chat";
  }
}

function updateGuide() {
  const el = $("guide-strip");
  const text = $("guide-text");
  const btn = $("guide-action");
  const backBtn = $("guide-back");
  const stepEl = $("guide-step");
  const chatHeading = $("chat-heading");
  const situationHint = $("situation-hint");
  if (!el || !text || !btn) return;

  const flow = currentFlow();
  const natural = naturalFlow();
  const started = hasStartedWork();

  let step = 1;
  let message = "";
  let label = "";
  let run = () => {};

  if (flow === "await") {
    el.hidden = true;
    if (chatHeading) chatHeading.textContent = "What are you working on?";
    if (situationHint) {
      situationHint.textContent = "";
      situationHint.hidden = true;
    }
    const sit = $("situation");
    if (sit && !sit.value) {
      sit.placeholder = "Phase 1 readiness for our product team…";
    }
    renderFlowCrumbs("await");
    if (backBtn) backBtn.hidden = true;
    syncArtefactEmpty(1, {
      focusScope: () => {},
      openGenerate: () => {},
      runGenerate: () => {},
    });
    return;
  }

  el.hidden = false;
  if (chatHeading) chatHeading.textContent = "Chat";
  if (situationHint) situationHint.hidden = true;

  const focusScope = () => {
    goToFlow("scope");
    renderInlineThreadCard();
    $("scope-inline")?.scrollIntoView({ block: "nearest" });
    document.querySelector('#scope-inline [data-inline-action="accept"]')?.focus();
  };

  const openGenerate = () => {
    goToFlow("generate");
    renderInlineThreadCard();
    document
      .querySelector('#scope-inline [data-inline-action="generate"]')
      ?.focus();
  };

  const runGenerate = () => {
    clearFlowOverride();
    revealWorkspace();
    const genBtn = $("deliverable-generate");
    if (genBtn && !genBtn.disabled) genBtn.click();
    else openGenerate();
  };

  if (flow === "scope") {
    step = 2;
    message = scopeConfirmed(state.scopeState)
      ? "Scope confirmed."
      : "Confirm scope to continue.";
    label = scopeConfirmed(state.scopeState) ? "Continue" : "Accept";
    run = scopeConfirmed(state.scopeState)
      ? () => goToFlow("generate")
      : () => scopeAction("accept");
  } else if (flow === "generate") {
    step = 3;
    message = state.currentOutputId
      ? "Generate again, or open the result."
      : "Generate the Gap analysis.";
    label = "Generate";
    run = runGenerate;
  } else {
    step = 4;
    const drawerOpen = document.body.classList.contains("lemo-drawer-open");
    message = drawerOpen
      ? "Gaps · Recommendations"
      : "Open the result to read Gaps.";
    label = "Open result";
    run = () => {
      openArtefactDrawer();
      if (state.currentOutputId) openOutput(state.currentOutputId);
      else {
        const fold = document.querySelector(".lemo-fold-gaps");
        if (fold) {
          fold.open = true;
          fold.scrollIntoView({ block: "nearest", behavior: "smooth" });
        }
      }
    };
  }

  if (stepEl) {
    // Crumbs carry progress — hide the redundant number chip.
    stepEl.hidden = true;
  }
  el.dataset.step = String(step);
  text.textContent = message;

  const drawerOpen = document.body.classList.contains("lemo-drawer-open");
  // Scope / generate: inline card owns CTA. Review + drawer open: drawer owns attention.
  if (flow === "scope" || flow === "generate" || (flow === "review" && drawerOpen)) {
    btn.hidden = true;
  } else {
    btn.hidden = false;
    btn.textContent = label;
    btn.onclick = (e) => {
      e.preventDefault();
      run();
    };
  }

  // Return control — hide when drawer already has Back (avoid dual backs).
  if (backBtn) {
    if (flow === "review" && drawerOpen) {
      backBtn.hidden = true;
    } else {
      const backTarget = FLOW_ORDER[Math.max(0, FLOW_ORDER.indexOf(flow) - 1)];
      const backLabel =
        backTarget === "await"
          ? "← Start"
          : `← ${FLOW_LABELS[backTarget]}`;
      backBtn.hidden = false;
      backBtn.textContent = backLabel;
      backBtn.onclick = (e) => {
        e.preventDefault();
        goBackFlow();
      };
    }
  }

  // Forward escape when viewing a past stage while a later one exists.
  // Inline scope/generate cards own the CTA — never dual Continue + Accept/Generate.
  const forward = $("guide-forward");
  const inlineOwnsCta =
    Boolean($("scope-inline") && !$("scope-inline").hidden) &&
    (flow === "scope" || flow === "generate");
  if (forward) {
    if (inlineOwnsCta || drawerOpen) {
      forward.hidden = true;
    } else if (state.uiFlow && natural !== flow) {
      forward.hidden = false;
      forward.textContent = `Back to ${FLOW_LABELS[natural]} →`;
      forward.onclick = (e) => {
        e.preventDefault();
        clearFlowOverride();
        syncWorkspaceStage();
        if (natural === "review") {
          openArtefactDrawer();
          activateTab("tab-artefact");
        }
      };
    } else {
      forward.hidden = true;
    }
  }

  renderFlowCrumbs(flow);
  syncArtefactEmpty(step, { focusScope, openGenerate, runGenerate });
  void started;
}

/** Drawer empty state — chat-first: no duplicate Accept/Generate (inline card owns CTA). */
function syncArtefactEmpty(step, actions) {
  const empty = $("artefact-empty");
  if (!empty) return;
  if (step === 2 || step === 3) empty.hidden = false;
  if (empty.hidden) return;
  const kicker = $("artefact-empty-kicker");
  const title = $("artefact-empty-title");
  const copy = $("artefact-empty-copy");
  const primary = $("artefact-empty-primary");
  const secondary = $("artefact-empty-outputs");
  if (!title || !copy || !primary) return;

  const chatFirst = document.body.classList.contains("lemo-chat-first");
  const chips = empty.querySelector(".lemo-scope-confirm-chips");
  if (chips) chips.hidden = true;
  const adjust = empty.querySelector(".lemo-scope-confirm-adjust");
  if (adjust) adjust.hidden = true;

  if (secondary) {
    secondary.hidden = true;
    secondary.textContent = "History";
  }

  if (chatFirst) {
    if (kicker) kicker.textContent = "Result";
    if (step === 2) {
      title.textContent = "Confirm scope in chat";
      copy.textContent = "Accept, Narrow, or Broaden on the scope card under the messages.";
      primary.hidden = false;
      primary.textContent = "Show scope card";
      primary.onclick = (e) => {
        e.preventDefault();
        actions.focusScope();
      };
    } else if (step === 3) {
      title.textContent = state.currentOutputId
        ? "Result ready"
        : "Generate from chat";
      copy.textContent = state.currentOutputId
        ? "Open History or generate again from the card in chat."
        : "Use Generate Gap analysis on the card under the messages.";
      primary.hidden = false;
      primary.textContent = state.currentOutputId
        ? "Open History"
        : "Show generate card";
      primary.onclick = (e) => {
        e.preventDefault();
        if (state.currentOutputId) activateTab("tab-outputs");
        else actions.openGenerate();
      };
      if (secondary && state.currentOutputId) {
        secondary.hidden = false;
        secondary.textContent = "← Back to result";
        secondary.onclick = (e) => {
          e.preventDefault();
          clearFlowOverride();
          goToFlow("review");
        };
      }
    } else {
      title.textContent = "No Gap analysis yet";
      copy.textContent = "Accept scope in chat, then generate. The report opens here.";
      primary.hidden = false;
      primary.textContent = "Show generate card";
      primary.onclick = (e) => {
        e.preventDefault();
        actions.openGenerate();
      };
    }
    return;
  }

  // Legacy centre-owned CTAs (non chat-first).
  if (!empty.querySelector(".lemo-scope-confirm-chips")) {
    const c = document.createElement("ul");
    c.className = "lemo-scope-confirm-chips";
    title.insertAdjacentElement("afterend", c);
  }
  const chipsEl = empty.querySelector(".lemo-scope-confirm-chips");
  const areas = state.scopeAreas?.length
    ? state.scopeAreas
    : ["Dimension / Phase from your situation"];
  if (chipsEl) {
    chipsEl.innerHTML = areas
      .map((a) => `<li>${escapeHtml(a)}</li>`)
      .join("");
    chipsEl.hidden = step !== 2;
  }

  let adjustEl = empty.querySelector(".lemo-scope-confirm-adjust");
  if (!adjustEl) {
    adjustEl = document.createElement("div");
    adjustEl.className = "lemo-inline-actions lemo-scope-confirm-adjust";
    adjustEl.innerHTML = `
      <button type="button" class="lemo-btn lemo-btn-ghost lemo-btn-sm" data-centre-scope="narrow">Narrow</button>
      <button type="button" class="lemo-btn lemo-btn-ghost lemo-btn-sm" data-centre-scope="broaden">Broaden</button>
      <button type="button" class="lemo-btn lemo-btn-ghost lemo-btn-sm" data-centre-scope="back">← Start</button>
    `;
    primary.parentElement?.appendChild(adjustEl);
    adjustEl.querySelectorAll("[data-centre-scope]").forEach((b) => {
      b.addEventListener("click", (e) => {
        e.preventDefault();
        const act = b.getAttribute("data-centre-scope");
        if (act === "back") goToFlow("await");
        else scopeAction(act);
      });
    });
  }
  adjustEl.hidden = step !== 2 || scopeConfirmed(state.scopeState);

  if (step === 2) {
    if (kicker) kicker.textContent = "Scope";
    title.textContent = scopeConfirmed(state.scopeState)
      ? "Scope confirmed"
      : "Is this the right scope?";
    copy.textContent = scopeConfirmed(state.scopeState)
      ? "Continue to generate the Gap analysis."
      : "Accept to continue. Narrow or Broaden if not.";
    primary.hidden = false;
    primary.textContent = scopeConfirmed(state.scopeState)
      ? "Continue to Generate"
      : "Accept scope";
    primary.onclick = (e) => {
      e.preventDefault();
      if (scopeConfirmed(state.scopeState)) goToFlow("generate");
      else scopeAction("accept");
    };
  } else if (step === 3) {
    if (kicker) kicker.textContent = "Step 3";
    title.textContent = "Generate Gap analysis";
    copy.textContent = state.currentOutputId
      ? "You already have a result — generate again or go back to it."
      : "One click. The result opens here.";
    primary.hidden = false;
    primary.textContent = "Generate Gap analysis";
    primary.onclick = (e) => {
      e.preventDefault();
      actions.runGenerate();
    };
    if (secondary && state.currentOutputId) {
      secondary.hidden = false;
      secondary.textContent = "← Back to result";
      secondary.onclick = (e) => {
        e.preventDefault();
        clearFlowOverride();
        goToFlow("review");
      };
    }
  } else {
    if (kicker) kicker.textContent = "";
    title.textContent = "No result yet";
    copy.textContent = "Generate a Gap analysis to see Gaps and Recommendations.";
    primary.hidden = false;
    primary.textContent = "Generate Gap analysis";
    primary.onclick = (e) => {
      e.preventDefault();
      actions.runGenerate();
    };
  }
}

async function ensureSession() {
  if (state.sessionId) return state.sessionId;
  const res = await apiFetch(paths.sessions, {
    method: "POST",
    body: jsonBody({
      working_context_id: state.contextId,
    }),
  });
  if (!res.ok) throw new Error("Could not create session");
  state.sessionId = res.data.id;
  return state.sessionId;
}

async function checkHealth() {
  const banner = $("runtime-banner");
  const res = await apiFetch(paths.health);
  if (!res.ok || res.offline) {
    if (banner) {
      banner.hidden = false;
      banner.textContent =
        "Cannot reach Lemo runtime. Is lemo-client still running on this machine?";
    }
    return;
  }
  const data = res.data || {};
  if (data.framework_reachable === false) {
    banner.hidden = false;
    banner.textContent =
      "Framework path unreachable — answers may abstain until the index/path is fixed.";
  } else if (data.status === "error") {
    banner.hidden = false;
    banner.textContent = "Runtime degraded — check /health details.";
  } else if (banner) {
    banner.hidden = true;
  }
  const trustHealth = $("trust-health");
  if (trustHealth) {
    trustHealth.textContent = `Health: ${data.status || "ok"}${
      data.framework_reachable === false ? " (framework unreachable)" : ""
    }`;
  }
}

async function loadDisclosure() {
  const res = await apiFetch(paths.disclosure);
  const el = $("trust-disclosure");
  if (!el) return;
  if (res.ok && res.data?.cloud_disclosure) {
    el.textContent = res.data.cloud_disclosure;
  } else {
    el.textContent =
      "Local-only by default. Cloud models require explicit profile configuration.";
  }
}

let lastMemorySnapshot = null;

function renderMemoryStrip(snapshot) {
  const host = $("memory-strip-content");
  if (!host) return;
  if (snapshot) lastMemorySnapshot = snapshot;
  const snap = snapshot || lastMemorySnapshot;
  if (!snap) {
    host.innerHTML =
      '<p class="lemo-memory-empty lemo-muted">Start a situation to populate working memory.</p>';
    return;
  }
  const flow = currentFlow();
  const artefactRaw =
    snap.last_artefact || snap.last_output || state.currentOutputId || "";
  const artefactLabel = !artefactRaw || artefactRaw === "—"
    ? "—"
    : artefactRaw.length > 14
      ? "ready"
      : String(artefactRaw);
  const all = [
    ["Scope", snap.scope || snap.scope_state || "—"],
    ["Coverage", snap.coverage || snap.coverage_status || "—"],
    ["Evidence", snap.evidence_bind || snap.repo_path || "—"],
    ["Framework", snap.framework_version || "—"],
    ["Presentation", snap.presentation_level || presentationLabel() || "—"],
    ["Artefact", artefactLabel],
    ["Context", snap.context_name || state.contextId || "—"],
  ];
  // Progressive memory: only what helps the current decision.
  let fields = all;
  if (flow === "scope") {
    fields = all.filter(([label]) => label === "Scope" || label === "Coverage");
  } else if (flow === "generate") {
    fields = all.filter(([label]) =>
      ["Scope", "Coverage", "Evidence"].includes(label)
    );
  } else if (flow === "review") {
    fields = all.filter(([label]) =>
      ["Scope", "Coverage", "Artefact"].includes(label)
    );
  }
  host.innerHTML = fields
    .map(
      ([label, val]) =>
        `<div class="lemo-memory-pair"><span class="lemo-memory-label">${escapeHtml(label)}</span><span class="lemo-memory-value">${escapeHtml(String(val))}</span></div>`
    )
    .join("");
}

async function refreshMemory() {
  if (!state.sessionId) return;
  const res = await apiFetch(paths.memory(state.sessionId));
  if (res.ok) {
    const snap = res.data || {};
    if (snap.scope_state) state.scopeState = snap.scope_state;
    const evidence =
      snap.evidence_binding || snap.evidence_bind || snap.repo_path || "";
    state.evidenceBound = Boolean(
      evidence && evidence !== "—" && evidence !== "unbound"
    );
    if (snap.last_artefact_id || snap.last_artefact) {
      state.currentOutputId =
        snap.last_artefact_id || snap.last_artefact || state.currentOutputId;
    }
    renderMemoryStrip({
      scope: snap.scope_state || snap.scope,
      coverage: snap.last_coverage_status || snap.coverage,
      evidence_bind: evidence || "—",
      framework_version: snap.framework_version,
      presentation_level: snap.presentation_level || presentationLabel(),
      last_artefact:
        snap.last_artefact_id || snap.last_artefact || state.currentOutputId,
      context_name: snap.working_context_name || snap.context_name || state.contextId,
    });
    if (snap.scope_summary || snap.scope_state) {
      showScope({
        scope_state: snap.scope_state,
        scope_proposal: snap.scope_summary,
      });
    }
    if (state.journeyStep === "scope") {
      setJourneyAdvanceEnabled(
        scopeConfirmed(state.scopeState),
        scopeConfirmed(state.scopeState) ? "" : "Confirm scope first"
      );
    }
    syncWorkspaceStage();
    return;
  }
  renderMemoryStrip({
    scope: state.lastTurn?.scope_state,
    coverage: state.lastTurn?.coverage_status || state.lastGrounded?.status,
    presentation_level: presentationLabel(),
    last_artefact: state.currentOutputId,
    context_name: state.contextId,
  });
  syncWorkspaceStage();
}

function citationsFromTurn(turn) {
  const grounded = turn?.grounded || turn?.assistant?.structured || state.lastGrounded;
  if (!grounded) return [];
  const sources = grounded.sources || grounded.citations || [];
  return Array.isArray(sources) ? sources : [];
}

function renderCitations(turn) {
  const list = $("citations-list");
  if (!list) return;
  const sources = citationsFromTurn(turn);
  list.innerHTML = "";
  if (!sources.length) {
    list.innerHTML = `<li class="lemo-muted">No citations in this turn. ${
      turn ? "" : "Send a message first."
    }</li>`;
    return;
  }
  for (const src of sources) {
    const li = document.createElement("li");
    li.className = "lemo-citation";
    const path = src.path || src.chunk_id || src.id || "—";
    const heading = src.heading || src.title || "";
    const excerpt = src.excerpt || src.text || "";
    const tag = src.official_or_local || src.provenance || "framework";
    li.innerHTML = `
      <div class="lemo-citation-path">${escapeHtml(path)}</div>
      ${heading ? `<strong>${escapeHtml(heading)}</strong>` : ""}
      <p>${escapeHtml(excerpt)}</p>
      <span class="lemo-citation-chip">${escapeHtml(String(tag))}</span>
      <button type="button" class="lemo-btn lemo-btn-ghost lemo-btn-sm lemo-passage-open" data-path="${escapeHtml(path)}">Open passage</button>
    `;
    list.appendChild(li);
  }
  list.querySelectorAll(".lemo-passage-open").forEach((btn) => {
    btn.addEventListener("click", () => openPassage(btn.dataset.path));
  });
}

function truncateWhy(text, max = 90) {
  const t = String(text || "").trim();
  if (!t) return "";
  if (t.length <= max) return t;
  const cut = t.slice(0, max);
  const space = cut.lastIndexOf(" ");
  return `${space > 40 ? cut.slice(0, space) : cut}…`;
}

/** Operator-facing why — strip engine / soft-confirm jargon. */
function polishWhy(text, confirmed) {
  let t = String(text || "").trim();
  t = t
    .replace(/\b(inferred from your situation text[^.]*\.?)/gi, "")
    .replace(/\b(dimensions\/phases mentioned)[^.]*\.?/gi, "")
    .replace(/\b(confirm or adjust before[^.]*\.?)/gi, "")
    .replace(/\b(multiple areas detected[^.]*\.?)/gi, "")
    .replace(/\b(soft[- ]?confirm[^.]*\.?)/gi, "")
    .replace(/\s{2,}/g, " ")
    .trim();
  if (!t || /^(from|before|and)\b/i.test(t)) {
    return confirmed
      ? "Scope is set — generate when ready."
      : "These areas match your situation.";
  }
  return truncateWhy(t, 90);
}

/** Drop coverage / synthesis walls from chat (card owns next step). */
function sanitizeChatAssistantText(text) {
  let t = String(text || "").trim();
  if (!t) return "";
  t = t
    .replace(/^partial coverage\s*:?\s*/i, "")
    .replace(/^covered\s*:?\s*/i, "")
    .replace(/^abstain(ed)?\s*:?\s*/i, "")
    .replace(/^framework evidence (addresses|references)\s*:?\s*/i, "")
    .replace(
      /^partial coverage from the framework index[^.]*\.?\s*/i,
      ""
    )
    .replace(/\bassistant notes unsupported aspects as gaps[^.]*\.?/gi, "")
    .replace(/\b\(synthesis\)\.?/gi, "")
    .replace(/\s{2,}/g, " ")
    .trim();
  // During scope/generate the inline card is enough — skip near-duplicate echoes.
  if (
    !t ||
    /^(open citations for passages\.?)$/i.test(t) ||
    t.length < 24
  ) {
    return "";
  }
  return t;
}

function renderInlineThreadCard() {
  const host = $("scope-inline");
  if (!host) return;
  const confirmed = scopeConfirmed(state.scopeState);
  const editing = Boolean(state.forceScopeEdit);
  const areas =
    state.scopeAreas?.length > 0
      ? state.scopeAreas
      : ["Scope from your situation"];
  const whyRaw =
    state.lastTurn?.scope_proposal?.rationale ||
    state.lastTurn?.scope_proposal?.note ||
    state.lastTurn?.assistant?.structured?.scope_proposal?.rationale ||
    "";
  const why = polishWhy(whyRaw, confirmed && !editing);

  if (confirmed && !editing) {
    const hasResult = Boolean(state.currentOutputId);
    const openResult = `<button type="button" class="lemo-text-link" data-inline-action="open-result"${
      hasResult
        ? ""
        : ' disabled aria-disabled="true" title="Generate a Gap analysis first"'
    }>Open result</button>`;
    host.hidden = false;
    host.innerHTML = `
      <div class="lemo-thread-card" role="region" aria-label="Generate Gap analysis">
        <p class="lemo-thread-card-title">Generate Gap analysis</p>
        <p class="lemo-thread-card-why">${escapeHtml(why)}</p>
        <ul class="lemo-thread-card-chips">${areas
          .map((a) => `<li>${escapeHtml(a)}</li>`)
          .join("")}</ul>
        <div class="lemo-thread-card-actions">
          <button type="button" class="lemo-btn lemo-btn-primary" data-inline-action="generate" aria-label="Generate Gap analysis">Generate Gap analysis</button>
          <button type="button" class="lemo-text-link" data-inline-action="edit-scope">Edit scope</button>
          ${openResult}
        </div>
      </div>`;
  } else if ((state.scopeState && state.scopeState !== "none") || editing) {
    host.hidden = false;
    host.innerHTML = `
      <div class="lemo-thread-card" role="region" aria-label="${editing ? "Adjust scope" : "Confirm scope"}">
        <p class="lemo-thread-card-title">${editing ? "Adjust scope" : "Confirm scope"}</p>
        <p class="lemo-thread-card-why">${escapeHtml(why)}</p>
        <ul class="lemo-thread-card-chips">${areas
          .map((a) => `<li>${escapeHtml(a)}</li>`)
          .join("")}</ul>
        <div class="lemo-thread-card-actions">
          <button type="button" class="lemo-btn lemo-btn-primary" data-inline-action="accept" aria-label="Accept proposed scope">${editing ? "Done" : "Accept scope"}</button>
          <button type="button" class="lemo-btn lemo-btn-secondary lemo-btn-sm" data-inline-action="narrow" aria-label="Narrow scope">Narrow</button>
          <button type="button" class="lemo-btn lemo-btn-secondary lemo-btn-sm" data-inline-action="broaden" aria-label="Broaden scope">Broaden</button>
        </div>
      </div>`;
  } else {
    host.hidden = true;
    host.innerHTML = "";
    return;
  }

  host.querySelectorAll("[data-inline-action]").forEach((btn) => {
    btn.addEventListener("click", (e) => {
      e.preventDefault();
      const act = btn.getAttribute("data-inline-action");
      if (act === "accept" || act === "narrow" || act === "broaden") {
        state.forceScopeEdit = false;
        scopeAction(act);
      } else if (act === "generate") {
        clearFlowOverride();
        $("deliverable-generate")?.click();
      } else if (act === "edit-scope") {
        state.forceScopeEdit = true;
        goToFlow("scope");
        renderInlineThreadCard();
        document
          .querySelector('#scope-inline [data-inline-action="narrow"]')
          ?.focus();
      } else if (act === "open-result") {
        openArtefactDrawer();
        if (state.currentOutputId) openOutput(state.currentOutputId);
        else activateTab("tab-artefact");
      }
    });
  });

  if (!confirmed || editing) {
    host.querySelector('[data-inline-action="accept"]')?.focus();
  }
}

function showScope(turn) {
  const section = $("scope-section");
  const card = $("scope-card");
  const proposal =
    turn?.scope_proposal ||
    turn?.assistant?.structured?.scope_proposal ||
    (turn?.scope_state && turn?.areas ? turn : null);
  const scopeState =
    turn?.scope_state ||
    proposal?.state ||
    state.scopeState ||
    state.lastTurn?.scope_state ||
    "";
  if (scopeState) state.scopeState = scopeState;
  if (!proposal && scopeState !== "accepted" && scopeState !== "narrowed" && scopeState !== "broadened") {
    if (section) section.hidden = true;
    renderInlineThreadCard();
    return;
  }
  if (section) section.hidden = true; // chat-first: inline card owns UI
  const areas = proposal?.areas || proposal?.dimensions || [];
  const rationale = proposal?.rationale || proposal?.note || "";
  const confirmed = ["accepted", "narrowed", "broadened"].includes(scopeState);
  const title =
    scopeState === "accepted"
      ? "Accepted scope"
      : scopeState === "narrowed"
        ? "Narrowed scope"
        : scopeState === "broadened"
          ? "Broadened scope"
          : "Proposed scope";
  if (card) {
    card.classList.add("lemo-motion-scope");
    const polished = polishWhy(rationale, confirmed);
    const note = polished
      ? `<p class="lemo-muted lemo-scope-note">${escapeHtml(polished)}</p>`
      : "";
    state.scopeAreas = areas
      .map((a) => (typeof a === "string" ? a : a.label || a.id || a.name || ""))
      .filter(Boolean);
    card.innerHTML = `
      <p class="lemo-scope-title">${escapeHtml(title)}</p>
      <ul class="lemo-scope-areas">${state.scopeAreas
        .map((label) => `<li>${escapeHtml(label)}</li>`)
        .join("")}</ul>
      ${note}
    `;
  } else {
    state.scopeAreas = areas
      .map((a) => (typeof a === "string" ? a : a.label || a.id || a.name || ""))
      .filter(Boolean);
  }
  document.querySelectorAll("#scope-section [data-scope-action]").forEach((btn) => {
    const action = btn.getAttribute("data-scope-action");
    const hide = confirmed && action === "accept";
    btn.hidden = hide;
    btn.disabled = hide;
  });
  renderInlineThreadCard();
}

const RAIL_WIDTH_KEY = "lemo.railWidth";
const RAIL_WIDTH_MIN = 72;
const RAIL_WIDTH_MAX = 192;

function applyRailWidth(px) {
  const w = Math.round(
    Math.min(RAIL_WIDTH_MAX, Math.max(RAIL_WIDTH_MIN, Number(px) || 84))
  );
  document.documentElement.style.setProperty("--lemo-rail-w", `${w}px`);
  return w;
}

function wireRailResize() {
  const handle = $("rail-resizer");
  const rail = $("lemo-rail");
  if (!handle || !rail) return;

  const saved = Number(localStorage.getItem(RAIL_WIDTH_KEY));
  if (saved) applyRailWidth(saved);

  let dragging = false;

  const onMove = (ev) => {
    if (!dragging) return;
    const x = ev.clientX ?? ev.touches?.[0]?.clientX;
    if (x == null) return;
    applyRailWidth(x);
  };

  const onUp = () => {
    if (!dragging) return;
    dragging = false;
    document.body.classList.remove("lemo-rail-resizing");
    window.removeEventListener("pointermove", onMove);
    window.removeEventListener("pointerup", onUp);
    window.removeEventListener("pointercancel", onUp);
    const raw = getComputedStyle(document.documentElement)
      .getPropertyValue("--lemo-rail-w")
      .trim();
    const px = Number.parseFloat(raw);
    if (Number.isFinite(px)) {
      try {
        localStorage.setItem(RAIL_WIDTH_KEY, String(Math.round(px)));
      } catch {
        /* ignore quota */
      }
    }
  };

  handle.addEventListener("pointerdown", (ev) => {
    if (window.matchMedia("(max-width: 640px)").matches) return;
    ev.preventDefault();
    dragging = true;
    document.body.classList.add("lemo-rail-resizing");
    handle.setPointerCapture?.(ev.pointerId);
    window.addEventListener("pointermove", onMove);
    window.addEventListener("pointerup", onUp);
    window.addEventListener("pointercancel", onUp);
  });

  handle.addEventListener("keydown", (ev) => {
    const step = ev.shiftKey ? 16 : 8;
    const cur =
      Number.parseFloat(
        getComputedStyle(document.documentElement).getPropertyValue(
          "--lemo-rail-w"
        )
      ) || 84;
    if (ev.key === "ArrowLeft") {
      ev.preventDefault();
      const w = applyRailWidth(cur - step);
      try {
        localStorage.setItem(RAIL_WIDTH_KEY, String(w));
      } catch {
        /* ignore */
      }
    } else if (ev.key === "ArrowRight") {
      ev.preventDefault();
      const w = applyRailWidth(cur + step);
      try {
        localStorage.setItem(RAIL_WIDTH_KEY, String(w));
      } catch {
        /* ignore */
      }
    }
  });
}

function openArtefactDrawer() {
  const drawer = $("pane-centre");
  if (drawer) drawer.hidden = false;
  document.body.classList.add("lemo-drawer-open");
  activateTab("tab-artefact");
  document.querySelectorAll(".lemo-rail-btn").forEach((b) => {
    b.classList.toggle(
      "lemo-rail-active",
      b.getAttribute("data-rail") === "drawer"
    );
  });
  updateGuide();
}

function closeArtefactDrawer() {
  const drawer = $("pane-centre");
  if (drawer) drawer.hidden = true;
  document.body.classList.remove("lemo-drawer-open");
  document.querySelectorAll(".lemo-rail-btn").forEach((b) =>
    b.classList.remove("lemo-rail-active")
  );
  // Land on generate so the packed card + Open result match the guide.
  if (
    document.body.classList.contains("lemo-chat-first") &&
    state.currentOutputId
  ) {
    state.uiFlow = "generate";
  }
  syncWorkspaceStage();
}

function openRailPanel(name) {
  openArtefactDrawer();
  activateTab("tab-more");
  const moreTools = $("sec-more-tools");
  if (moreTools) moreTools.open = true;
  const map = {
    map: "sec-map",
    unknowns: "sec-unknowns",
    catalogue: "sec-catalogue",
    repo: "sec-repo",
    journey: "sec-journeys",
    session: "sec-sessions",
    packet: "sec-packet",
  };
  const id = map[name];
  if (id) {
    const el = $(id);
    if (el) {
      el.open = true;
      let parent = el.parentElement;
      while (parent) {
        if (parent.matches?.("details")) parent.open = true;
        parent = parent.parentElement;
      }
      el.scrollIntoView({ block: "nearest", behavior: "smooth" });
    }
  }
  if (name === "packet") loadAgentPacket();
  if (name === "map") refreshMap();
  if (name === "unknowns") refreshUnknowns();
  if (name === "catalogue") refreshCatalogue($("catalogue-filter")?.value);
  document.querySelectorAll(".lemo-rail-btn").forEach((b) => {
    b.classList.toggle("lemo-rail-active", b.getAttribute("data-rail") === name);
  });
}

async function scopeAction(action) {
  if (!state.sessionId) return;
  const res = await apiFetch(paths.scope(state.sessionId), {
    method: "POST",
    body: jsonBody({ action, note: "" }),
  });
  if (res.missing) {
    alert(missingMessage("POST /sessions/{id}/scope"));
    return;
  }
  if (!res.ok) {
    alert(res.data?.message || res.data?.error || "Scope action failed");
    return;
  }
  await refreshMemory();
  showScope({
    scope_state: res.data?.scope_state,
    scope_proposal: res.data?.scope_proposal,
  });
  state.scopeState = res.data?.scope_state || state.scopeState;
  state.lastTurn = {
    ...(state.lastTurn || {}),
    scope_state: state.scopeState,
    scope_proposal: res.data?.scope_proposal,
  };
  if (scopeConfirmed(state.scopeState)) {
    setJourneyAdvanceEnabled(true);
    clearFlowOverride();
    goToFlow("generate");
    renderInlineThreadCard();
    document
      .querySelector('#scope-inline [data-inline-action="generate"]')
      ?.focus();
  } else if (state.journeyStep === "scope") {
    setJourneyAdvanceEnabled(false, "Confirm scope first");
  }
  syncWorkspaceStage();
}

async function refreshSplit() {
  if (!state.sessionId) return;
  const res = await apiFetch(paths.split(state.sessionId));
  const fw = $("split-framework");
  const pr = $("split-product");
  const un = $("split-unknown");
  if (res.ok && res.data) {
    const d = res.data;
    const fwItems = d.framework_says || d.framework || d.framework_items || [];
    const prItems = d.product_shows || d.product || d.product_items || [];
    const unItems = d.unknown || d.unknown_items || [];
    const fmt = (items) => {
      if (!Array.isArray(items) || !items.length) return "—";
      return items
        .map((x) => (typeof x === "string" ? x : x.text || x.title || JSON.stringify(x)))
        .join("\n\n");
    };
    fw.textContent = fmt(fwItems);
    pr.textContent = fmt(prItems);
    un.textContent = fmt(unItems);
    return;
  }
  const grounded = state.lastGrounded;
  fw.textContent = grounded?.answer || grounded?.text || state.lastTurn?.assistant?.text || "—";
  pr.textContent = grounded?.product_evidence || "Product evidence not separated yet.";
  un.textContent = grounded?.unknowns || "Unknowns appear in the Unknowns panel.";
}

async function refreshUnknowns() {
  const list = $("unknowns-list");
  const panel = $("sec-unknowns");
  if (!state.sessionId) {
    setEmpty(list, "No session.");
    if (panel) panel.open = false;
    return;
  }
  const res = await apiFetch(paths.unknowns(state.sessionId));
  if (res.missing) {
    renderList(list, [], () => {}, missingMessage("unknowns"));
    if (panel) panel.open = false;
    return;
  }
  const items = res.ok ? res.data?.items || res.data?.unknowns || [] : [];
  if (!items.length) {
    renderList(list, [], () => {}, "No open unknowns.");
    if (panel) panel.open = false;
    return;
  }
  const openItems = items.filter((i) => (i.status || "open") === "open");
  if (!openItems.length) {
    renderList(list, [], () => {}, "No open unknowns.");
    if (panel) panel.open = false;
    return;
  }
  // Don't steal attention before scope is confirmed — chat already shows abstain.
  const scopeOk = scopeConfirmed(state.scopeState);
  if (panel) panel.open = Boolean(scopeOk && openItems.length);
  renderList(list, openItems, (li, item) => {
    const rawKind =
      item.label ||
      item.kind ||
      (String(item.code || "").toUpperCase() === "FRAMEWORK-CANNOT-ANSWER"
        ? "abstain"
        : item.code || "need-from-you");
    const kindLabel = String(rawKind)
      .replace(/[_-]+/g, " ")
      .replace(/\bframework cannot answer\b/i, "Framework cannot answer")
      .replace(/\babstain\b/i, "Framework cannot answer")
      .replace(/\bneed from you\b/i, "Need from you");
    let title = item.title || item.text || item.message || item.prompt || item.id || "";
    if (/^FRAMEWORK[_-]CANNOT[_-]ANSWER$/i.test(String(title).trim())) {
      title = "Not enough framework grounding yet — add detail or evidence.";
    }
    const uid = escapeHtml(item.id);
    li.className = "lemo-list-item lemo-unknown-row";
    li.innerHTML = `<div><span class="lemo-badge lemo-badge-sm">${escapeHtml(kindLabel)}</span>
      <strong>${escapeHtml(title)}</strong></div>
      <div class="lemo-unknown-row-actions">
        <input type="text" class="lemo-input lemo-input-sm" data-note-for="${uid}" placeholder="Note (required to resolve or dismiss)" aria-label="Resolution note for ${uid}"/>
        <button type="button" class="lemo-btn lemo-btn-primary lemo-btn-sm" data-resolve="${uid}">Resolve</button>
        <button type="button" class="lemo-btn lemo-btn-secondary lemo-btn-sm" data-dismiss="${uid}">Dismiss</button>
      </div>`;
    li.querySelector(`[data-resolve="${uid}"]`)?.addEventListener("click", () => {
      const note = li.querySelector(`[data-note-for="${uid}"]`)?.value || "";
      if (!note.trim()) {
        alert("A note is required to resolve.");
        return;
      }
      resolveUnknown(item.id, "user_provided", note);
    });
    li.querySelector(`[data-dismiss="${uid}"]`)?.addEventListener("click", () => {
      const note = li.querySelector(`[data-note-for="${uid}"]`)?.value || "";
      if (!note.trim()) {
        alert("A dismiss reason is required.");
        return;
      }
      resolveUnknown(item.id, "dismiss", note);
    });
  }, "");
}

async function resolveUnknown(uid, action = "user_provided", note = "") {
  if (!state.sessionId) return;
  if (!(note || "").trim()) {
    alert(
      action === "dismiss"
        ? "A dismiss reason is required."
        : "A note is required to resolve."
    );
    return;
  }
  const res = await apiFetch(`${paths.unknowns(state.sessionId)}/${uid}`, {
    method: "POST",
    body: jsonBody({ action, note }),
  });
  if (res.missing) {
    alert(missingMessage("unknown resolve"));
    return;
  }
  if (!res.ok) {
    alert(res.data?.message || "Could not resolve unknown");
    return;
  }
  await refreshUnknowns();
}

function buildOrientationMap(cells) {
  const grid = $("orientation-map");
  if (!grid) return;
  grid.innerHTML = "";
  const corner = document.createElement("div");
  corner.className = "lemo-map-cell lemo-map-cell-header";
  corner.textContent = "";
  grid.appendChild(corner);
  for (let p = 1; p <= 7; p++) {
    const h = document.createElement("div");
    h.className = "lemo-map-cell lemo-map-cell-header";
    h.textContent = `P${p}`;
    h.setAttribute("role", "columnheader");
    grid.appendChild(h);
  }
  for (let d = 1; d <= 12; d++) {
    const rh = document.createElement("div");
    rh.className = "lemo-map-cell lemo-map-cell-header";
    rh.textContent = `D${d}`;
    rh.setAttribute("role", "rowheader");
    grid.appendChild(rh);
    for (let p = 1; p <= 7; p++) {
      const key = `${d}-${p}`;
      const on = cells?.[key] || cells?.[`${d}:${p}`];
      const cell = document.createElement("button");
      cell.type = "button";
      cell.className = `lemo-map-cell lemo-map-cell-btn${on ? " lemo-map-cell-on" : ""}`;
      cell.setAttribute("role", "gridcell");
      cell.setAttribute("aria-label", `Dimension ${d}, Phase ${p}${on ? ", highlighted" : ""}`);
      cell.title = on ? String(on) : "Propose Dimension/Phase scope";
      cell.textContent = on ? "•" : "";
      cell.dataset.dimension = String(d);
      cell.dataset.phase = String(p);
      cell.addEventListener("click", async () => {
        if (!state.sessionId) await ensureSession();
        // FR-032: map expands proposal only — user must Accept / Narrow / Broaden
        const note = `Dimension ${d} Phase ${p}`;
        const res = await apiFetch(paths.scope(state.sessionId), {
          method: "POST",
          body: jsonBody({ action: "propose", note }),
        });
        if (res.missing) {
          alert(missingMessage("POST /sessions/{id}/scope"));
          return;
        }
        if (!res.ok) {
          alert(res.data?.message || "Map scope propose failed");
          return;
        }
        state.scopeState = res.data?.scope_state || "proposed";
        await refreshMemory();
        showScope({
          scope_state: state.scopeState,
          scope_proposal: res.data?.scope_proposal,
        });
        if (state.journeyStep === "scope") {
          setJourneyAdvanceEnabled(false, "Confirm scope first");
        }
        revealWorkspace();
        document.getElementById("scope-section")?.scrollIntoView({ block: "nearest" });
      });
      grid.appendChild(cell);
    }
  }
}

async function refreshMap() {
  if (!state.sessionId) {
    buildOrientationMap({});
    return;
  }
  const res = await apiFetch(paths.map(state.sessionId));
  if (res.ok) {
    buildOrientationMap(res.data?.highlights || res.data?.cells || {});
    return;
  }
  buildOrientationMap({});
}

async function refreshSpine() {
  const list = $("spine-list");
  if (!state.sessionId) {
    renderList(list, [], () => {}, "No session.");
    return;
  }
  const res = await apiFetch(paths.spine(state.sessionId));
  if (res.missing) {
    const caps = await apiFetch(paths.capabilities);
    if (caps.ok && Array.isArray(caps.data?.capabilities)) {
      renderList(
        list,
        caps.data.capabilities,
        (li, c) => {
          li.textContent = `${c.name || c.id}: ${c.enabled ? "enabled" : "refused"}`;
        },
        ""
      );
      return;
    }
    renderList(list, [], () => {}, missingMessage("spine"));
    return;
  }
  const steps = res.data?.steps || res.data?.items || res.data?.capabilities || [];
  renderList(
    list,
    steps,
    (li, s) => {
      const name = s.title || s.name || s.capability_id || s.id;
      const status = s.status || s.kind || (s.enabled === false ? "refused" : s.enabled ? "enabled" : "");
      li.textContent = `${name}${status ? ` — ${status}` : ""}`;
    },
    "Spine empty."
  );
}

async function refreshSessions() {
  const sel = $("session-picker");
  if (!sel) return;
  const res = await apiFetch(paths.sessions);
  sel.innerHTML = "";
  if (!res.ok) return;
  const sessions = res.data?.sessions || [];
  for (const s of sessions) {
    const opt = document.createElement("option");
    opt.value = s.id;
    opt.textContent = s.title || s.id.slice(0, 8);
    if (s.id === state.sessionId) opt.selected = true;
    sel.appendChild(opt);
  }
}

async function loadSession(id) {
  state.sessionId = id;
  const res = await apiFetch(paths.session(id));
  const messagesEl = $("messages");
  if (messagesEl) messagesEl.innerHTML = "";
  if (res.ok) {
    const session = res.data?.session || res.data;
    if (session?.scope_state) state.scopeState = session.scope_state;
  }
  if (res.ok && res.data?.messages) {
    for (const m of res.data.messages) {
      const text =
        m.role === "assistant" ? sanitizeChatAssistantText(m.text) : m.text;
      if (m.role === "assistant" && !text) return;
      appendMessage(m.role, text, m.coverage_status);
      if (m.role === "assistant" && m.structured) {
        state.lastGrounded = m.structured;
      }
    }
  }
  await Promise.all([
    refreshMemory(),
    refreshUnknowns(),
    refreshMap(),
    refreshSpine(),
    refreshSplit(),
    loadAgentPacket(),
    refreshOutputs(),
    refreshPins(),
  ]);
}

async function refreshContexts() {
  const sel = $("context-picker");
  const res = await apiFetch(paths.contexts);
  sel.innerHTML = '<option value="">— none —</option>';
  if (res.missing) {
    const opt = document.createElement("option");
    opt.value = "";
    opt.textContent = missingMessage("contexts");
    sel.appendChild(opt);
    return;
  }
  if (!res.ok) return;
  const items = res.data?.contexts || res.data || [];
  for (const c of items) {
    const opt = document.createElement("option");
    opt.value = c.id;
    opt.textContent = c.name || c.id;
    if (c.id === state.contextId) opt.selected = true;
    sel.appendChild(opt);
  }
}

async function refreshCatalogue(filter = "", { force = false } = {}) {
  const list = $("catalogue-list");
  const trimmed = (filter || "").trim();
  if (!force && trimmed.length < 2) {
    setEmpty(
      list,
      "Type ≥2 characters to search the catalogue (avoids dumping the full tree)."
    );
    return;
  }
  const q = trimmed ? `?q=${encodeURIComponent(trimmed)}` : "";
  const res = await apiFetch(paths.catalogue + q);
  if (res.missing) {
    renderList(list, [], () => {}, missingMessage("catalogue"));
    return;
  }
  const items = res.ok
    ? res.data?.concepts || res.data?.items || res.data?.entries || []
    : [];
  renderList(
    list,
    items.slice(0, 24),
    (li, item) => {
      const title = item.label || item.title || item.id;
      li.innerHTML = `<strong>${escapeHtml(title)}</strong>
        <div class="lemo-muted lemo-citation-path">${escapeHtml(item.path || "")}</div>
        <button type="button" class="lemo-btn lemo-btn-ghost lemo-btn-sm" data-id="${escapeHtml(item.id)}">Related</button>`;
      li.querySelector("button")?.addEventListener("click", () => showRelated(item.id));
    },
    "Catalogue empty or unavailable."
  );
}

async function showRelated(id) {
  const res = await apiFetch(paths.catalogueRelated(id));
  const list = $("skills-list");
  if (res.missing) {
    setEmpty(list, missingMessage("related"));
    return;
  }
  const related = res.data?.relationships || res.data?.related || [];
  renderList(
    list,
    related,
    (li, r) => {
      const title = r.label_for_ui || r.target_id || r.title || r.id;
      const prov = r.provenance || "inferred";
      li.innerHTML = `${escapeHtml(title)} <span class="lemo-badge lemo-badge-inferred">${escapeHtml(prov)}</span>`;
    },
    "No related entries."
  );
}

function currentSituationText() {
  const fromInput = $("situation")?.value?.trim() || "";
  if (fromInput) return fromInput;
  return (state.draftSituation || "").trim();
}

function toolPolicyLine(s) {
  const req = s.required_tools || [];
  const opt = s.optional_tools || [];
  const forb = s.forbidden_tools || [];
  const bits = [];
  bits.push(req.length ? `required: ${req.join(", ")}` : "required: none (offline-valid)");
  if (opt.length) bits.push(`optional: ${opt.join(", ")}`);
  if (forb.length) bits.push(`forbidden: ${forb.join(", ")}`);
  return bits.join(" · ");
}

function renderSkillCard(li, s) {
  const title = s.title || s.name || s.id;
  const purpose = s.purpose || "";
  const outcome = s.success_outcome || "";
  li.className = "lemo-skill-card";
  li.innerHTML = `
    <div class="lemo-skill-card-head">
      <strong>${escapeHtml(title)}</strong>
      <button type="button" class="lemo-btn lemo-btn-primary lemo-btn-sm" data-skill="${escapeHtml(s.id)}">Invoke</button>
    </div>
    ${purpose ? `<p class="lemo-muted lemo-skill-purpose">${escapeHtml(purpose)}</p>` : ""}
    <p class="lemo-muted lemo-skill-tools">${escapeHtml(toolPolicyLine(s))}</p>
    ${outcome ? `<p class="lemo-muted lemo-skill-outcome">Done when: ${escapeHtml(outcome)}</p>` : ""}`;
  li.querySelector("button")?.addEventListener("click", () => invokeSkill(s.id, s));
}

function showSkillDetail(payload) {
  const el = $("skill-detail");
  if (!el) return;
  const title = payload.title || payload.skill_id || "Skill";
  const purpose = payload.purpose || "";
  const playbook = payload.steps || [];
  const done = payload.steps_done || [];
  const outcome = payload.success_outcome || "";
  const traj = payload.success_trajectory || "";
  const hint = payload.next_hint || "";
  const refuse = payload.refuse;
  if (refuse) {
    el.hidden = false;
    el.innerHTML = `<p class="lemo-skill-refuse"><strong>Refused:</strong> ${escapeHtml(
      refuse.message || payload.message || "Skill invoke refused"
    )}</p>`;
    return;
  }
  const playbookHtml = playbook.length
    ? `<ol class="lemo-skill-playbook">${playbook
        .map((step) => {
          const text = typeof step === "string" ? step : step.label || step.title || "";
          return `<li>${escapeHtml(text)}</li>`;
        })
        .join("")}</ol>`
    : "";
  const doneHtml = done.length
    ? `<ul class="lemo-list">${done
        .map((s) => {
          const label = s.label || s.title || s.id || s.effect || "Step";
          return `<li>${escapeHtml(label)}</li>`;
        })
        .join("")}</ul>`
    : "";
  el.hidden = false;
  el.innerHTML = `
    <h3 class="lemo-pane-subtitle">${escapeHtml(title)}</h3>
    ${purpose ? `<p class="lemo-muted">${escapeHtml(purpose)}</p>` : ""}
    <p class="lemo-muted lemo-skill-tools">${escapeHtml(toolPolicyLine(payload))}</p>
    ${outcome ? `<p><strong>Success:</strong> ${escapeHtml(outcome)}</p>` : ""}
    ${traj ? `<p class="lemo-muted">${escapeHtml(traj)}</p>` : ""}
    ${playbookHtml ? `<h4 class="lemo-pane-subtitle">Playbook</h4>${playbookHtml}` : ""}
    ${doneHtml ? `<h4 class="lemo-pane-subtitle">Steps done</h4>${doneHtml}` : ""}
    ${hint ? `<p class="lemo-muted" role="status">${escapeHtml(hint)}</p>` : ""}`;
}

async function discoverSkills() {
  openOptionalTool("sec-catalogue");
  const situation = currentSituationText();
  const filterHint = $("catalogue-filter")?.value?.trim() || "";
  const body = {
    situation: situation || filterHint,
    top_k: 5,
  };
  const res = await apiFetch(paths.skillsDiscover, {
    method: "POST",
    body: jsonBody(body),
  });
  const list = $("skills-list");
  if (res.missing) {
    setEmpty(list, missingMessage("skills discover"));
    return;
  }
  if (!body.situation) {
    setEmpty(
      list,
      "Enter a situation (or a short filter) before discovering skills."
    );
    return;
  }
  const skills = res.data?.skills || [];
  renderList(list, skills, renderSkillCard, "No skills suggested for this situation.");
  const detail = $("skill-detail");
  if (detail) {
    detail.hidden = true;
    detail.innerHTML = "";
  }
}

async function invokeSkill(skillId, preview = null) {
  if (!state.sessionId) await ensureSession();
  if (preview) showSkillDetail(preview);
  const res = await apiFetch(paths.skillInvoke(state.sessionId, skillId), {
    method: "POST",
    body: jsonBody({}),
  });
  if (res.missing) {
    alert(missingMessage("skill invoke"));
    return;
  }
  const status = $("skill-microflow-status");
  const payload = res.data || {};
  if (payload.outcome === "refused" || payload.refuse) {
    const msg =
      payload.refuse?.message || payload.message || "Skill invoke refused";
    if (status) status.textContent = msg;
    showSkillDetail(payload);
    return;
  }
  showSkillDetail(payload);
  const steps = payload.steps_done || [];
  const hint = payload.next_hint || "";
  showSkillSteps(steps, hint || payload.message);
  if (payload.open_passage) {
    await openPassage(payload.open_passage);
  }
  if (payload.scope_state) {
    state.scopeState = payload.scope_state;
  }
  if (payload.scope_proposal || payload.scope_state === "proposed") {
    state.scopeState = payload.scope_state || "proposed";
    showScope({
      scope_state: state.scopeState,
      scope_proposal: payload.scope_proposal,
    });
    if (state.journeyStep === "scope" || !scopeConfirmed(state.scopeState)) {
      setJourneyAdvanceEnabled(false, "Confirm scope first");
    }
    document.getElementById("scope-section")?.scrollIntoView({ block: "nearest" });
  }
  await refreshSpine();
  await refreshMemory();
}

async function refreshJourneys() {
  const list = $("journeys-list");
  const res = await apiFetch(paths.journeys);
  const fallback = [
    "Understand current state",
    "Define target state",
    "Design solution",
    "Build",
    "Deploy",
    "Operate",
    "Improve",
  ].map((title, i) => ({ phase: i + 1, title }));
  const items = res.missing
    ? fallback
    : res.data?.journeys || res.data || fallback;
  // Status list only — Start Phase 1 / Advance below drive the journey.
  renderList(
    list,
    items,
    (li, j) => {
      const phase = j.phase ?? (typeof j.id === "string" ? parseInt(j.id.match(/\d+/)?.[0] || "0", 10) : 0);
      const title = j.title || j.id || `Phase ${phase}`;
      li.textContent = `P${phase || "?"} — ${title}`;
    },
    "No journeys."
  );
}

async function refreshTemplates() {
  const list = $("templates-list");
  const res = await apiFetch(paths.templates);
  if (res.missing) {
    renderList(list, [], () => {}, missingMessage("templates"));
    return;
  }
  const items = res.data?.templates || res.data || [];
  renderList(
    list,
    items,
    (li, t) => {
      li.innerHTML = `${escapeHtml(t.name || t.id)}
        <button type="button" class="lemo-btn lemo-btn-ghost lemo-btn-sm">Start copy</button>`;
      li.querySelector("button")?.addEventListener("click", async () => {
        const r = await apiFetch(paths.templateStart(t.id), { method: "POST", body: jsonBody({}) });
        if (r.missing) alert(missingMessage("template start"));
        else if (r.ok) alert("Working copy created under assistant paths.");
      });
    },
    "No templates."
  );
}

async function refreshOutputs() {
  const list = $("outputs-list");
  const res = await apiFetch(paths.outputs);
  if (res.missing) {
    renderList(list, [], () => {}, missingMessage("outputs library"));
    return;
  }
  const items = res.data?.entries || res.data?.outputs || [];
  const listItems = Array.isArray(items) ? items : [];
  renderList(
    list,
    listItems,
    (li, o) => {
      li.textContent = o.title || o.id;
      li.addEventListener("click", () => openOutput(o.id));
    },
    "Outputs INDEX empty."
  );
}

async function openOutput(id) {
  openArtefactDrawer();
  state.currentOutputId = id;
  const res = await apiFetch(paths.output(id));
  const body = $("artefact-body");
  if (!res.ok) {
    setEmpty(body, "Could not load output.");
    return;
  }
  const md = res.data?.markdown || res.data?.content || res.data?.body || "";
  body.classList.remove("lemo-motion-artefact");
  // reflow so animation can replay
  void body.offsetWidth;
  body.classList.add("lemo-motion-artefact");
  body.innerHTML = renderMarkdown(md, { artefact: true });
  await hydrateMermaid(body);
  wirePassageLinks(body, "");
  activateTab("tab-artefact");
  clearFlowOverride();
  await refreshMemory();
  syncWorkspaceStage();
}

async function loadAgentPacket() {
  const pre = $("packet-preview");
  if (!state.sessionId) {
    pre.textContent = "";
    return;
  }
  const res = await apiFetch(paths.packet(state.sessionId));
  if (res.missing) {
    pre.textContent = missingMessage("agent packet");
    return;
  }
  pre.textContent = res.ok ? JSON.stringify(res.data, null, 2) : "";
}

async function refreshPins() {
  const list = $("pins-list");
  const res = state.sessionId ? await apiFetch(paths.pins(state.sessionId)) : null;
  const pins = res?.ok ? res.data?.pins || [] : state.localPins;
  renderList(
    list,
    pins,
    (li, p) => {
      li.textContent =
        typeof p === "string" ? p : p.concept_ref || p.concept || p.id;
    },
    "No pins yet."
  );
}

async function refreshProducts() {
  const list = $("products-list");
  if (!state.sessionId) return;
  const res = await apiFetch(paths.products(state.sessionId));
  if (res.missing) {
    renderList(list, [], () => {}, missingMessage("products"));
    return;
  }
  const items = res.ok ? res.data?.products || res.data || [] : [];
  renderList(
    list,
    items,
    (li, p) => {
      li.textContent = p.name || p.label || JSON.stringify(p);
    },
    "No product binds."
  );
}

async function refreshAttachments() {
  const list = $("attachments-list");
  if (!state.sessionId) return;
  const res = await apiFetch(paths.attachments(state.sessionId));
  if (res.missing) {
    renderList(list, [], () => {}, missingMessage("attachments"));
    return;
  }
  const items = res.ok ? res.data?.attachments || [] : [];
  renderList(
    list,
    items,
    (li, a) => {
      li.textContent = `${a.name || a.id} (user-provided)`;
    },
    "No attachments."
  );
}

async function refreshSetup() {
  const banner = $("setup-banner");
  if (!banner) return;
  const res = await apiFetch(paths.setup);
  if (res.missing) {
    banner.hidden = true;
    return;
  }
  if (!res.ok) {
    banner.hidden = true;
    return;
  }
  const checks = res.data?.checks || res.data?.steps || [];
  const failing = checks.filter((c) => c.ok === false || c.done === false);
  const completeFalse = res.data?.complete === false;
  const degraded = res.data?.degraded_ok === true && failing.length > 0;
  if (completeFalse || degraded || failing.length > 0) {
    banner.hidden = false;
    const labels = failing
      .map((c) => c.message || c.id || c.label || "check")
      .slice(0, 4)
      .join("; ");
    banner.textContent = labels
      ? `First-run setup: ${failing.length} issue(s) — ${labels}`
      : "First-run setup incomplete.";
  } else {
    banner.hidden = true;
  }
}

function revealWorkspace() {
  const wasAwaiting = document.body.classList.contains("lemo-awaiting-situation");
  document.body.classList.add("lemo-workspace-open");
  if (wasAwaiting) {
    document.body.classList.add("lemo-chrome-entering");
    window.setTimeout(() => {
      document.body.classList.remove("lemo-chrome-entering");
    }, 320);
  }
  persist("lemo.workspaceOpen", true);
  syncWorkspaceStage();
}

function autosaveDraft() {
  const situation = $("situation");
  if (!situation) return;
  const text = situation.value;
  if (text.trim()) {
    persist(STORAGE_DRAFT_KEY, text);
    persist(STORAGE_DRAFT_LOCAL_AT, new Date().toISOString());
    state.draftSituation = text;
    // Draft chrome only on the start screen — never compete with workspace / after dismiss.
    const draftBanner = $("draft-banner");
    if (draftBanner && (hasStartedWork() || state.draftDismissed)) {
      draftBanner.hidden = true;
    }
  }
}

async function openPassage(path) {
  const modal = $("passage-modal");
  const body = $("passage-body");
  const norm = normalizeFrameworkPath(path, state.passageBasePath || "");
  const resolved = norm.kind === "passage" ? norm.path : path;
  state.passageBasePath = resolved;
  const res = await apiFetch(
    `${paths.passage}?path=${encodeURIComponent(resolved)}`
  );
  if (res.missing) {
    body.innerHTML = `<p class="lemo-empty">${escapeHtml(missingMessage("passage"))}</p>`;
  } else if (res.ok) {
    body.innerHTML = renderMarkdown(
      res.data?.content || res.data?.markdown || res.data?.text || ""
    );
    await hydrateMermaid(body);
    wirePassageLinks(body, resolved);
  } else {
    body.innerHTML = `<p class="lemo-empty">Passage unavailable: <code>${escapeHtml(
      resolved
    )}</code>. Framework links open inside Lemo — not as browser file URLs.</p>`;
  }
  modal.showModal();
}

function activateTab(tabId) {
  document.querySelectorAll(".lemo-tab").forEach((t) => {
    const active = t.id === tabId;
    t.classList.toggle("lemo-tab-active", active);
    t.setAttribute("aria-selected", active ? "true" : "false");
  });
  const panelId = $(tabId)?.getAttribute("aria-controls");
  document.querySelectorAll(".lemo-tab-panel").forEach((p) => {
    p.hidden = p.id !== panelId;
  });
}

const COMMANDS = [
  { id: "new-session", label: "New session", run: () => $("session-new")?.click() },
  {
    id: "contexts",
    label: "Working contexts",
    run: () => openRailPanel("session"),
  },
  { id: "settings", label: "Open settings", run: () => $("open-settings")?.click() },
  { id: "palette-health", label: "Refresh health", run: () => checkHealth() },
  {
    id: "focus-scope",
    label: "Focus scope card",
    run: () => {
      goToFlow("scope");
      renderInlineThreadCard();
      document
        .querySelector('#scope-inline [data-inline-action="accept"]')
        ?.focus();
    },
  },
  {
    id: "generate",
    label: "Generate Gap analysis",
    run: () => {
      clearFlowOverride();
      $("deliverable-generate")?.click();
    },
  },
  {
    id: "open-result",
    label: "Open result drawer",
    run: () => {
      openArtefactDrawer();
      if (state.currentOutputId) openOutput(state.currentOutputId);
    },
  },
  {
    id: "outputs",
    label: "Open History",
    run: () => {
      openArtefactDrawer();
      activateTab("tab-outputs");
    },
  },
  {
    id: "citations",
    label: "Open Citations",
    run: () => {
      openArtefactDrawer();
      activateTab("tab-citations");
    },
  },
  {
    id: "split",
    label: "Open Split view",
    run: () => {
      openArtefactDrawer();
      activateTab("tab-split");
      refreshSplit();
    },
  },
  {
    id: "compare",
    label: "Open Compare",
    run: () => {
      openArtefactDrawer();
      activateTab("tab-compare");
    },
  },
  {
    id: "find",
    label: "Open Find / pins",
    run: () => {
      openArtefactDrawer();
      activateTab("tab-find");
      refreshPins();
    },
  },
  {
    id: "map",
    label: "Open orientation map",
    run: () => openRailPanel("map"),
  },
  {
    id: "unknowns",
    label: "Open unknowns",
    run: () => openRailPanel("unknowns"),
  },
  {
    id: "catalogue",
    label: "Open catalogue",
    run: () => openRailPanel("catalogue"),
  },
  {
    id: "skills",
    label: "Discover skills",
    run: () => {
      openRailPanel("catalogue");
      discoverSkills();
    },
  },
  {
    id: "journey",
    label: "Start Phase 1 journey",
    run: () => {
      openRailPanel("journey");
      $("journey-phase1")?.click();
    },
  },
  {
    id: "templates",
    label: "Open templates",
    run: () => {
      openArtefactDrawer();
      activateTab("tab-more");
      const el = $("sec-templates");
      if (el) {
        el.open = true;
        el.scrollIntoView({ block: "nearest" });
      }
      refreshTemplates();
    },
  },
  {
    id: "repo",
    label: "Bind local repo",
    run: () => openRailPanel("repo"),
  },
  {
    id: "packet",
    label: "Agent packet",
    run: () => openRailPanel("packet"),
  },
  {
    id: "presentation",
    label: "Focus presentation level",
    run: () => $("presentation-level")?.focus(),
  },
  {
    id: "export",
    label: "Export PDF",
    run: () => $("artefact-export-pdf")?.click(),
  },
  { id: "print", label: "Print", run: () => window.print() },
];

function openPalette() {
  const dialog = $("command-palette");
  const input = $("palette-input");
  const results = $("palette-results");
  const render = (q) => {
    results.innerHTML = "";
    const needle = (q || "").toLowerCase();
    const filtered = COMMANDS.filter((c) => c.label.toLowerCase().includes(needle));
    for (const cmd of filtered) {
      const li = document.createElement("li");
      const btn = document.createElement("button");
      btn.type = "button";
      btn.textContent = cmd.label;
      btn.addEventListener("click", () => {
        dialog.close();
        cmd.run();
      });
      li.appendChild(btn);
      results.appendChild(li);
    }
  };
  input.value = "";
  render("");
  input.oninput = () => render(input.value);
  dialog.showModal();
  setTimeout(() => input.focus(), 50);
}

async function loadSettingsPanel() {
  try {
    const profilesList = $("profiles-list");
    if (profilesList) {
      const res = await apiFetch(paths.llmProfiles);
      if (res.missing) {
        renderList(profilesList, [], () => {}, missingMessage("LLM profiles"));
      } else if (res.ok) {
        renderList(
          profilesList,
          res.data?.profiles || [],
          (li, p) => {
            li.textContent = `${p.name || p.id} (key_present: ${p.key_present ? "yes" : "no"})`;
          },
          "No profiles."
        );
      } else {
        renderList(profilesList, [], () => {}, "Could not load profiles.");
      }
    }
    const snip = await apiFetch(paths.llmCursorSnippet);
    const snipEl = $("cursor-snippet");
    if (snipEl) {
      snipEl.textContent = snip.ok
        ? snip.data?.snippet || JSON.stringify(snip.data, null, 2)
        : missingMessage("cursor snippet");
    }
    const egress = await apiFetch(paths.egress);
    const egressEl = $("egress-log");
    if (egressEl) {
      egressEl.textContent = egress.ok
        ? JSON.stringify(egress.data, null, 2)
        : missingMessage("egress audit");
    }
  } catch (err) {
    const snipEl = $("cursor-snippet");
    if (snipEl) {
      snipEl.textContent = `Settings load error: ${err?.message || err}`;
    }
  }
}

function applyConfidentialBanner() {
  const banner = $("confidential-banner");
  const toggle = $("confidential-toggle");
  if (toggle) toggle.checked = state.confidential;
  if (banner) banner.hidden = !state.confidential;
}

async function handleTurn(turn) {
  state.lastTurn = turn;
  if (turn.scope_state) state.scopeState = turn.scope_state;
  revealWorkspace();
  const cov = turn.coverage_status || turn.assistant?.coverage_status;
  setCoverageBadge(cov);
  state.lastGrounded = turn.grounded || turn.assistant?.structured || null;
  showScope(turn);
  renderCitations(turn);
  await refreshSplit();
  if (turn.artefact?.id) {
    await openOutput(turn.artefact.id);
  }
  await Promise.all([
    refreshMemory(),
    refreshUnknowns(),
    refreshMap(),
    refreshSpine(),
    loadAgentPacket(),
  ]);
  syncWorkspaceStage();
  if (state.notify && "Notification" in window && Notification.permission === "granted") {
    new Notification("Lemo", { body: "Turn complete." });
  }
}

function wireTabs() {
  document.querySelectorAll(".lemo-tab").forEach((tab) => {
    tab.addEventListener("click", () => activateTab(tab.id));
  });
  document.querySelectorAll("[data-open-tab]").forEach((btn) => {
    btn.addEventListener("click", (e) => {
      e.preventDefault();
      const id = btn.getAttribute("data-open-tab");
      if (!id) return;
      openArtefactDrawer();
      activateTab(id);
      if (id === "tab-split") refreshSplit();
      if (id === "tab-find") refreshPins();
    });
  });
}

function wireGlossary() {
  const tip = $("glossary-tip");
  let timer;
  async function lookup(term, x, y) {
    const res = await apiFetch(paths.glossary(term));
    tip.hidden = false;
    tip.style.left = `${x}px`;
    tip.style.top = `${y}px`;
    if (res.missing || !res.ok) {
      tip.textContent = "Not in glossary.";
    } else {
      tip.textContent = res.data?.definition || res.data?.text || "—";
    }
  }
  document.addEventListener("mouseup", (e) => {
    const sel = window.getSelection()?.toString().trim();
    if (!sel || sel.length > 48) return;
    clearTimeout(timer);
    timer = setTimeout(() => lookup(sel, e.clientX, e.clientY + 12), 300);
  });
  document.addEventListener("mousedown", () => {
    tip.hidden = true;
  });
  $("situation")?.addEventListener("blur", (e) => {
    const word = e.target.value.split(/\s/).pop();
    if (word && word.length > 3) lookup(word, 80, 80);
  });
}

function wireEvents() {
  const form = $("situation-form");
  const input = $("situation");
  const sendBtn = $("send");

  // Header dialogs first — keep reachable even if a later binder throws.
  $("open-settings")?.addEventListener("click", () => {
    const drawer = $("settings-drawer");
    if (!drawer) return;
    drawer.showModal();
    loadSettingsPanel();
  });
  $("open-palette")?.addEventListener("click", openPalette);

  input?.addEventListener("keydown", (e) => {
    if ((e.metaKey || e.ctrlKey) && e.key === "Enter") {
      e.preventDefault();
      form?.requestSubmit();
    }
  });

  form?.addEventListener("submit", async (e) => {
    e.preventDefault();
    const text = input.value.trim();
    if (!text) return;
    sendBtn.disabled = true;
    input.disabled = true;
    appendMessage("user", text);
    await clearServerDraft();
    $("draft-banner").hidden = true;
    input.value = "";
    try {
      const sid = await ensureSession();
      const body = { text };
      if (state.presentationLevel) body.presentation_level = state.presentationLevel;
      const res = await postTurnMessage(sid, body);
      if (!res.ok) {
        const err = res.data || {};
        appendMessage(
          "assistant",
          err.message || err.error || `Request failed (${res.status})`,
          "abstain"
        );
      } else {
        const turn = res.data;
        const assistant = turn.assistant || turn.message;
        const hasScope =
          Boolean(turn.scope_proposal || turn.scope_state) ||
          Boolean(assistant?.structured?.scope_proposal);
        const chatText = sanitizeChatAssistantText(
          assistant?.text || turn.message?.text || ""
        );
        // Scope/generate: inline card owns the reply — don't echo a second bubble.
        if (chatText && !hasScope) {
          appendMessage(
            "assistant",
            chatText,
            turn.coverage_status || assistant?.coverage_status
          );
        }
        setLocalTurnProgress("done");
        await handleTurn(turn);
      }
    } catch {
      appendMessage(
        "assistant",
        "Could not reach the local Lemo runtime. Restart with: lemo-client",
        "abstain"
      );
      await checkHealth();
    } finally {
      window.setTimeout(closeTurnProgressStream, 400);
      sendBtn.disabled = false;
      input.disabled = false;
      input.focus();
    }
  });

  input?.addEventListener("input", () => {
    autosaveDraft();
    clearTimeout(draftSaveTimer);
    draftSaveTimer = window.setTimeout(() => {
      pushDraftToServer();
    }, 450);
  });

  $("presentation-level")?.addEventListener("change", async (e) => {
    state.presentationLevel = e.target.value;
    persist("lemo.presentationLevel", state.presentationLevel);
    if (!state.sessionId) {
      renderMemoryStrip({
        presentation_level: presentationLabel(),
        context_name: state.contextId,
      });
      return;
    }
    const res = await apiFetch(paths.presentation(state.sessionId), {
      method: "POST",
      body: jsonBody({ level: state.presentationLevel || null }),
    });
    if (res.missing) {
      await refreshMemory();
      return;
    }
    await refreshMemory();
  });

  document.querySelectorAll("[data-scope-action]").forEach((btn) => {
    btn.addEventListener("click", () => scopeAction(btn.dataset.scopeAction));
  });

  $("session-new")?.addEventListener("click", async () => {
    state.sessionId = null;
    $("messages").innerHTML = "";
    await ensureSession();
    await refreshSessions();
    await refreshMemory();
  });

  $("session-picker")?.addEventListener("change", (e) => {
    if (e.target.value) loadSession(e.target.value);
  });

  $("context-create")?.addEventListener("click", async () => {
    const name = $("context-name")?.value?.trim();
    if (!name) return;
    const res = await apiFetch(paths.contexts, {
      method: "POST",
      body: jsonBody({ name }),
    });
    if (res.missing) {
      alert(missingMessage("contexts"));
      return;
    }
    if (res.ok) state.contextId = res.data.id;
    persist("lemo.contextId", state.contextId);
    await refreshContexts();
  });

  $("context-picker")?.addEventListener("change", (e) => {
    state.contextId = e.target.value || null;
    persist("lemo.contextId", state.contextId);
    refreshMemory();
  });

  $("repo-bind")?.addEventListener("click", async () => {
    if (!state.sessionId) await ensureSession();
    const path = $("repo-path")?.value?.trim();
    const res = await apiFetch(paths.repoPath(state.sessionId), {
      method: "POST",
      body: jsonBody({ repo_path: path }),
    });
    const status = $("repo-status");
    if (res.missing) status.textContent = missingMessage("repo_path");
    else if (!res.ok) status.textContent = res.data?.message || "Refused or invalid path.";
    else {
      status.textContent = "Path bound.";
      state.evidenceBound = true;
      syncWorkspaceStage();
    }
  });

  $("product-add")?.addEventListener("click", async () => {
    if (!state.sessionId) await ensureSession();
    const name = $("product-name")?.value?.trim();
    if (!name) return;
    const res = await apiFetch(paths.products(state.sessionId), {
      method: "POST",
      body: jsonBody({ product_name: name, name }),
    });
    if (!res.missing && res.ok) await refreshProducts();
    else
      alert(
        res.missing
          ? missingMessage("products")
          : res.data?.message || res.data?.error || "Add failed"
      );
  });

  $("deliverable-generate")?.addEventListener("click", async () => {
    if (!state.sessionId) await ensureSession();
    const status = $("deliverable-status");
    status.textContent = "Generating…";
    openOptionalProgressStream(state.sessionId, { flow: "generate" });
    const situationText =
      $("situation")?.value?.trim() ||
      document.querySelector(".lemo-msg-user .lemo-msg-body")?.textContent?.trim() ||
      "";
    const res = await apiFetch(paths.deliverablesGenerate, {
      method: "POST",
      body: jsonBody({
        session_id: state.sessionId,
        type: $("deliverable-type")?.value || "gap_analysis",
        situation: situationText,
      }),
    });
    if (res.missing) {
      closeTurnProgressStream();
      status.textContent = missingMessage("deliverables");
      return;
    }
    const data = res.data || {};
    const refuseCode = data.code || data.refuse?.code;
    const isRefuse =
      !res.ok ||
      (refuseCode &&
        (String(refuseCode).startsWith("refuse") ||
          refuseCode === "unsupported_type" ||
          refuseCode === "export_path_forbidden"));
    if (isRefuse) {
      status.textContent =
        data.message ||
        data.refuse?.message ||
        (refuseCode ? `Not supported (${refuseCode}).` : "Request refused.");
      closeTurnProgressStream();
      return;
    }
    setLocalTurnProgress("done");
    window.setTimeout(closeTurnProgressStream, 400);
    status.textContent = "Generated.";
    await refreshOutputs();
    const artefactId =
      data.artefact?.id ||
      data.deliverable?.id ||
      data.deliverable_id ||
      data.id ||
      data.entry?.id;
    const inlineMd =
      (typeof data.markdown === "string" && data.markdown) ||
      (typeof data.paths?.md_preview === "string" && data.paths.md_preview) ||
      null;
    if (artefactId) {
      await openOutput(artefactId);
    } else if (inlineMd) {
      const empty = $("artefact-empty");
      if (empty) empty.hidden = true;
      const body = $("artefact-body");
      body.innerHTML = renderMarkdown(inlineMd, { artefact: true });
      await hydrateMermaid(body);
      wirePassageLinks(body, "");
      activateTab("tab-artefact");
    }
    // Keep chat coverage on the artefact chip — don't fall back to abstain.
    setCoverageBadge(
      state.lastGrounded?.status || state.lastTurn?.coverage_status || ""
    );
    syncWorkspaceStage();
  });

  // Centre primary/secondary actions are wired in syncArtefactEmpty / ensureGenerateEmpty.

  $("packet-copy")?.addEventListener("click", async () => {
    let text = $("packet-preview")?.textContent || "";
    if (!text) {
      await loadAgentPacket();
      text = $("packet-preview")?.textContent || "";
    }
    if (!text) return;
    if (state.confidential && !window.confirm("Confidential packet copy — continue?")) return;
    await navigator.clipboard.writeText(text);
  });

  $("packet-import-btn")?.addEventListener("click", async () => {
    const raw = $("packet-import")?.value?.trim();
    if (!raw) return;
    let parsed;
    try {
      parsed = JSON.parse(raw);
    } catch {
      alert("Invalid JSON — import refused.");
      return;
    }
    const res = await apiFetch(paths.packetImport, {
      method: "POST",
      body: jsonBody(parsed),
    });
    if (res.missing) alert(missingMessage("packet import"));
    else if (!res.ok) alert(res.data?.message || "Import refused.");
    else alert("Packet imported.");
  });

  $("compare-run")?.addEventListener("click", async () => {
    if (!state.contextId) {
      alert("Select a working context first.");
      return;
    }
    const a = $("compare-a")?.value;
    const b = $("compare-b")?.value;
    const res = await apiFetch(
      `${paths.compare(state.contextId)}?left=${encodeURIComponent(a)}&right=${encodeURIComponent(b)}`
    );
    if (res.ok) renderCompareResult(res.data);
    else {
      const host = $("compare-result");
      if (host) host.textContent = missingMessage("compare");
    }
  });

  $("find-query")?.addEventListener("keydown", async (e) => {
    if (e.key !== "Enter" || !state.currentOutputId) return;
    const res = await apiFetch(
      `${paths.outputFind(state.currentOutputId)}?q=${encodeURIComponent(e.target.value)}`
    );
    const list = $("find-results");
    if (!res.ok) {
      renderList(list, [], () => {}, missingMessage("find"));
      return;
    }
    const matches =
      res.data?.matches ||
      (res.data?.line_numbers || []).map((n) => ({ line: n, excerpt: `Line ${n}` }));
    renderList(
      list,
      matches,
      (li, m) => {
        const line = m.line || m.line_number;
        li.textContent = line
          ? `L${line}: ${m.excerpt || m.line || ""}`
          : m.excerpt || JSON.stringify(m);
        li.tabIndex = 0;
        li.addEventListener("click", () => {
          const body = $("artefact-body");
          if (!body || !line) return;
          const target = body.querySelector(`[data-line="${line}"]`) || body;
          target.scrollIntoView({ block: "center", behavior: "smooth" });
          activateTab("tab-artefact");
        });
      },
      "No matches."
    );
  });

  $("pin-add")?.addEventListener("click", async () => {
    const concept = $("pin-concept")?.value?.trim();
    if (!concept) return;
    if (state.sessionId) {
      const res = await apiFetch(paths.pins(state.sessionId), {
        method: "POST",
        body: jsonBody({ concept_ref: concept, concept }),
      });
      if (res.missing || !res.ok) {
        state.localPins.push(concept);
        persist("lemo.pins", state.localPins);
      }
    } else {
      state.localPins.push(concept);
      persist("lemo.pins", state.localPins);
    }
    await refreshPins();
  });

  let catalogueFilterTimer = null;
  $("catalogue-filter")?.addEventListener("input", (e) => {
    const value = e.target.value;
    window.clearTimeout(catalogueFilterTimer);
    catalogueFilterTimer = window.setTimeout(() => {
      refreshCatalogue(value);
    }, 200);
  });
  $("skills-discover")?.addEventListener("click", discoverSkills);

  $("journey-phase1")?.addEventListener("click", () => startJourneyPhase(1));

  async function journeyAdvance(body = {}) {
    if (!state.sessionId) return;
    const res = await apiFetch(paths.journeyAdvance(state.sessionId), {
      method: "POST",
      body: jsonBody(body),
    });
    if (res.missing) {
      alert(missingMessage("journey advance"));
      return;
    }
    if (!res.ok) {
      setJourneyStatus(res.data);
      const code = res.data?.code;
      if (code === "scope_unconfirmed") {
        document.getElementById("scope-section")?.scrollIntoView({ block: "nearest" });
        document.querySelector('[data-scope-action="accept"]')?.focus();
      } else if (code === "situation_required") {
        $("situation")?.focus();
      } else if (code === "generate_required") {
        const gen = $("sec-generate");
        if (gen) gen.open = true;
        $("deliverable-generate")?.focus();
      } else {
        alert(res.data?.message || "Journey advance failed");
      }
      return;
    }
    setJourneyAdvanceEnabled(true);
    setJourneyStatus(res.data);
    if (res.data?.step === "generate") {
      const gen = $("sec-generate");
      if (gen) gen.open = true;
      $("deliverable-generate")?.focus();
    }
    if (res.data?.step === "scope") {
      document.getElementById("scope-section")?.scrollIntoView({ block: "nearest" });
    }
  }

  $("journey-advance")?.addEventListener("click", () => journeyAdvance({}));
  $("journey-exit")?.addEventListener("click", () => journeyAdvance({ exit: true }));
  $("journey-skip-scope")?.addEventListener("click", () => {
    const skip = $("journey-skip-scope")?.dataset?.skip || "scope";
    journeyAdvance({ skip });
  });

  $("attachment-upload")?.addEventListener("click", async () => {
    if (!state.sessionId) await ensureSession();
    const file = $("attachment-file")?.files?.[0];
    if (!file) return;
    const text = await file.text();
    const res = await apiFetch(paths.attachments(state.sessionId), {
      method: "POST",
      body: jsonBody({
        filename: file.name,
        mime: file.type || "text/plain",
        content: text,
      }),
    });
    if (res.missing) alert(missingMessage("attachments"));
    else if (!res.ok) alert(res.data?.message || "Upload refused.");
    else await refreshAttachments();
  });

  $("feedback-up")?.addEventListener("click", () => submitFeedback(1));
  $("feedback-down")?.addEventListener("click", () => submitFeedback(-1));

  $("artefact-back")?.addEventListener("click", () => {
    goToFlow("generate");
  });

  $("artefact-regenerate")?.addEventListener("click", () => {
    goToFlow("generate");
    requestAnimationFrame(() => {
      const btn = $("deliverable-generate");
      if (btn && !btn.disabled) btn.click();
    });
  });

  $("artefact-show-sidebar")?.addEventListener("click", () => {
    goToFlow("scope");
    renderInlineThreadCard();
    $("scope-inline")?.scrollIntoView({ block: "nearest" });
  });

  $("drawer-close")?.addEventListener("click", () => {
    closeArtefactDrawer();
  });

  document.querySelectorAll(".lemo-rail-btn").forEach((btn) => {
    btn.addEventListener("click", () => {
      const name = btn.getAttribute("data-rail");
      if (name === "drawer") {
        openArtefactDrawer();
        if (state.currentOutputId) openOutput(state.currentOutputId);
        else activateTab("tab-artefact");
        return;
      }
      if (name) openRailPanel(name);
    });
  });

  wireRailResize();

  $("artefact-export-pdf")?.addEventListener("click", async () => {
    if (!state.currentOutputId) {
      alert("Open an output first.");
      return;
    }
    if (state.confidential && !window.confirm("Confidential export — continue?")) return;
    const res = await apiFetch(paths.outputPdf(state.currentOutputId), { method: "POST" });
    if (res.missing) {
      setArtefactExportStatus(missingMessage("PDF export"));
      window.print();
    } else if (res.ok) {
      const outPath = res.data?.path || res.data?.url;
      if (outPath) setArtefactExportStatus(`Export saved: ${outPath}`);
      else setArtefactExportStatus("Export completed.");
      if (res.data?.url) window.open(res.data.url, "_blank");
    } else {
      setArtefactExportStatus(res.data?.message || "Export failed — using print.");
      window.print();
    }
  });

  $("artefact-print")?.addEventListener("click", () => window.print());

  $("trust-refresh")?.addEventListener("click", () => {
    checkHealth();
    loadDisclosure();
  });

  $("lane-save")?.addEventListener("click", async () => {
    const lane = document.querySelector('input[name="llm-lane"]:checked')?.value;
    const res = await apiFetch(paths.llmLane, {
      method: "PUT",
      body: jsonBody({ lane }),
    });
    if (res.missing) alert(missingMessage("LLM lane"));
  });

  $("profile-create")?.addEventListener("click", async () => {
    const name = $("profile-name")?.value?.trim();
    const res = await apiFetch(paths.llmProfiles, {
      method: "POST",
      body: jsonBody({ name }),
    });
    if (res.missing) alert(missingMessage("profiles"));
    else await loadSettingsPanel();
  });

  $("llm-paste-submit")?.addEventListener("click", async () => {
    const doc = $("llm-paste")?.value;
    const res = await apiFetch(paths.llmPaste, {
      method: "POST",
      body: jsonBody({ document: doc }),
    });
    if (res.missing) alert(missingMessage("paste config"));
    else await loadSettingsPanel();
  });

  $("cursor-handoff")?.addEventListener("click", async () => {
    if (!state.sessionId) await ensureSession();
    const res = await apiFetch(paths.cursorHandoff(state.sessionId), { method: "POST", body: jsonBody({}) });
    if (res.missing) alert(missingMessage("cursor handoff"));
    else if (res.ok) $("cursor-snippet").textContent = JSON.stringify(res.data, null, 2);
  });

  $("backup-create")?.addEventListener("click", async () => {
    const res = await apiFetch(paths.backup, { method: "POST", body: jsonBody({}) });
    if (res.ok && res.data?.archive) {
      state.lastBackup = res.data.archive;
      persist("lemo.lastBackup", state.lastBackup);
      alert(`Backup created: ${res.data.archive}`);
    } else {
      alert(res.missing ? missingMessage("backup") : "Backup failed.");
    }
  });

  $("backup-restore")?.addEventListener("click", async () => {
    if (!window.confirm("Overwrite local data with backup?")) return;
    const file = $("backup-file")?.files?.[0];
    let body = { confirm_overwrite: true };
    if (file) {
      const buf = await file.arrayBuffer();
      const bytes = new Uint8Array(buf);
      let binary = "";
      for (let i = 0; i < bytes.length; i++) binary += String.fromCharCode(bytes[i]);
      body.archive_b64 = btoa(binary);
    } else {
      const archive = state.lastBackup || load("lemo.lastBackup", null);
      if (!archive) {
        alert("Create a backup first, or choose a backup file.");
        return;
      }
      body.archive = archive;
    }
    const res = await apiFetch(paths.backupRestore, {
      method: "POST",
      body: jsonBody(body),
    });
    alert(
      res.missing
        ? missingMessage("restore")
        : res.ok
          ? "Restored."
          : res.data?.message || "Restore failed."
    );
  });

  $("ops-reindex")?.addEventListener("click", async () => {
    const res = await apiFetch(paths.opsReindex, { method: "POST", body: jsonBody({}) });
    $("ops-status").textContent = res.missing
      ? missingMessage("reindex")
      : res.ok
        ? "Reindex started."
        : "Reindex failed.";
  });

  $("ops-update-check")?.addEventListener("click", async () => {
    const res = await apiFetch(paths.opsUpdateCheck, { method: "POST", body: jsonBody({}) });
    $("ops-status").textContent = res.ok ? JSON.stringify(res.data) : missingMessage("update-check");
  });

  $("confidential-toggle")?.addEventListener("change", async (e) => {
    state.confidential = e.target.checked;
    persist("lemo.confidential", state.confidential);
    applyConfidentialBanner();
    if (state.currentOutputId) {
      await apiFetch(paths.outputConfidential(state.currentOutputId), {
        method: "POST",
        body: jsonBody({ confidential: state.confidential }),
      });
    }
  });

  const syncNotify = async (checked) => {
    state.notify = checked;
    persist("lemo.notify", state.notify);
    const header = $("notify-toggle");
    const settings = $("notify-toggle-settings");
    if (header) header.checked = checked;
    if (settings) settings.checked = checked;
    if (state.notify && "Notification" in window && Notification.permission === "default") {
      await Notification.requestPermission();
    }
  };
  $("notify-toggle")?.addEventListener("change", (e) => syncNotify(e.target.checked));
  $("notify-toggle-settings")?.addEventListener("change", (e) =>
    syncNotify(e.target.checked)
  );

  $("draft-restore")?.addEventListener("click", async () => {
    const draft = (load(STORAGE_DRAFT_KEY, "") || state.draftSituation || "").trim();
    const sit = $("situation");
    if (sit) sit.value = draft;
    state.draftSituation = draft;
    state.draftDismissed = true;
    $("draft-banner").hidden = true;
    persist(STORAGE_DRAFT_KEY, draft);
    persist(STORAGE_DRAFT_LOCAL_AT, new Date().toISOString());
    syncWorkspaceStage();
    sit?.focus();
  });

  $("draft-discard")?.addEventListener("click", async () => {
    state.draftDismissed = true;
    state.draftSituation = "";
    const banner = $("draft-banner");
    if (banner) banner.hidden = true;
    persist(STORAGE_DRAFT_KEY, "");
    persist(STORAGE_DRAFT_LOCAL_AT, "");
    persist(STORAGE_DRAFT_MIRROR, "");
    await clearServerDraft();
  });

  document.addEventListener("keydown", (e) => {
    if ((e.metaKey || e.ctrlKey) && e.key.toLowerCase() === "k") {
      e.preventDefault();
      openPalette();
    }
    if (e.key === "Escape") {
      const dialog = $("command-palette");
      if (dialog?.open) {
        dialog.close();
        e.preventDefault();
        return;
      }
      const settings = $("settings-drawer");
      if (settings?.open) {
        try {
          settings.close();
        } catch {
          settings.hidden = true;
        }
        e.preventDefault();
        return;
      }
      if (document.body.classList.contains("lemo-drawer-open")) {
        closeArtefactDrawer();
        e.preventDefault();
      }
    }
  });

}

async function submitFeedback(score) {
  const why = $("feedback-why")?.value?.trim() || "";
  const payload = {
    score,
    why,
    session_id: state.sessionId,
    ts: new Date().toISOString(),
  };
  const res = await apiFetch(paths.feedback, {
    method: "POST",
    body: jsonBody(payload),
  });
  if (res.missing) {
    state.localFeedback.push(payload);
    persist("lemo.feedback", state.localFeedback);
  }
}

async function boot() {
  try {
    wireTabs();
    wireEvents();
    wireGlossary();
    // Do not restore an empty 3-column shell — wait until the user starts.
    $("open-workspace")?.addEventListener("click", () => revealWorkspace());
    const pl = $("presentation-level");
    if (pl && state.presentationLevel) pl.value = state.presentationLevel;
    const notify = $("notify-toggle");
    if (notify) notify.checked = state.notify;
    const notifySettings = $("notify-toggle-settings");
    if (notifySettings) notifySettings.checked = state.notify;
    applyConfidentialBanner();
    buildOrientationMap({});
    renderMemoryStrip(null);
    await Promise.all([
      checkHealth(),
      loadDisclosure(),
      refreshSessions(),
      refreshContexts(),
      refreshCatalogue(""),
      refreshJourneys(),
      refreshTemplates(),
      refreshOutputs(),
      refreshSetup(),
    ]);
    await reconcileDraftsOnLoad();
    syncWorkspaceStage();
    $("situation")?.focus();
  } catch (err) {
    console.error("Lemo Client boot failed", err);
    const banner = $("runtime-banner");
    if (banner) {
      banner.hidden = false;
      banner.textContent =
        "Client failed to start. Hard-refresh the page (⌘⇧R). If it persists, restart lemo-client.";
    }
    const health = $("trust-health");
    if (health) health.textContent = "Health: client error";
  }
}

boot();