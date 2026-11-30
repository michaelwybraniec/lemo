/** Contract paths with graceful degradation when routes are not wired yet. */

export async function apiFetch(path, options = {}) {
  const headers = { ...(options.headers || {}) };
  if (options.body !== undefined && !headers["Content-Type"]) {
    headers["Content-Type"] = "application/json";
  }
  try {
    const res = await fetch(path, { ...options, headers });
    const text = await res.text();
    let data = null;
    if (text) {
      try {
        data = JSON.parse(text);
      } catch {
        data = text;
      }
    }
    return {
      ok: res.ok,
      status: res.status,
      data,
      missing: res.status === 404,
    };
  } catch (err) {
    return {
      ok: false,
      status: 0,
      data: { message: err?.message || "network_error" },
      missing: false,
      offline: true,
    };
  }
}

export function jsonBody(obj) {
  return JSON.stringify(obj ?? {});
}

export const paths = {
  health: "/health",
  disclosure: "/disclosure",
  diagnostics: "/diagnostics",
  sessions: "/sessions",
  session: (id) => `/sessions/${id}`,
  messages: (id) => `/sessions/${id}/messages`,
  memory: (id) => `/sessions/${id}/memory`,
  split: (id) => `/sessions/${id}/split`,
  unknowns: (id) => `/sessions/${id}/unknowns`,
  map: (id) => `/sessions/${id}/map`,
  scope: (id) => `/sessions/${id}/scope`,
  presentation: (id) => `/sessions/${id}/presentation_level`,
  repoPath: (id) => `/sessions/${id}/repo_path`,
  packet: (id) => `/sessions/${id}/agent_packet`,
  spine: (id) => `/sessions/${id}/spine`,
  pins: (id) => `/sessions/${id}/pins`,
  products: (id) => `/sessions/${id}/products`,
  cursorHandoff: (id) => `/sessions/${id}/cursor-handoff`,
  attachments: (id) => `/sessions/${id}/attachments`,
  skillInvoke: (id, skillId) => `/sessions/${id}/skills/${skillId}/invoke`,
  contexts: "/contexts",
  context: (id) => `/contexts/${id}`,
  catalogue: "/catalogue",
  catalogueRelated: (id) => `/catalogue/${id}/related`,
  skillsDiscover: "/skills/discover",
  capabilities: "/capabilities",
  deliverablesGenerate: "/deliverables/generate",
  outputs: "/outputs",
  output: (id) => `/outputs/${id}`,
  outputPdf: (id) => `/outputs/${id}/export.pdf`,
  outputConfidential: (id) => `/outputs/${id}/confidential`,
  outputFind: (id) => `/outputs/${id}/find`,
  passage: "/framework/passage",
  glossary: (term) => `/glossary/${encodeURIComponent(term)}`,
  templates: "/templates",
  templateStart: (id) => `/templates/${id}/start`,
  compare: (ctxId) => `/contexts/${ctxId}/artefacts/compare`,
  setup: "/setup",
  drafts: "/drafts",
  sessionEvents: (id) => `/sessions/${id}/events`,
  egress: "/audit/egress",
  feedback: "/feedback",
  feedbackExport: "/feedback/export",
  journeys: "/journeys",
  journeyPhase1: "/journeys/phase-01/start",
  journeyPhaseStart: (phase) =>
    `/journeys/phase-${String(phase).padStart(2, "0")}/start`,
  journeyAdvance: (id) => `/sessions/${id}/journeys/advance`,
  packetImport: "/packets/import",
  backup: "/backup",
  backupRestore: "/backup/restore",
  opsReindex: "/ops/reindex",
  opsUpdateCheck: "/ops/update-check",
  llmPresets: "/settings/llm/presets",
  llmProfiles: "/settings/llm/profiles",
  llmProfile: (id) => `/settings/llm/profiles/${id}`,
  llmLane: "/settings/llm/lane",
  llmPaste: "/settings/llm/paste",
  llmCursorSnippet: "/settings/llm/cursor/snippet",
};