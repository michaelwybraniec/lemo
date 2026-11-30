export function $(id) {
  return document.getElementById(id);
}

export function escapeHtml(s) {
  return String(s ?? "")
    .replaceAll("&", "&amp;")
    .replaceAll("<", "&lt;")
    .replaceAll(">", "&gt;")
    .replaceAll('"', "&quot;");
}

export function setEmpty(el, message) {
  if (!el) return;
  el.innerHTML = `<p class="lemo-empty">${escapeHtml(message)}</p>`;
}

export function renderList(el, items, renderItem, emptyMsg) {
  if (!el) return;
  el.innerHTML = "";
  if (!items?.length) {
    const li = document.createElement("li");
    li.className = "lemo-muted";
    li.textContent = emptyMsg;
    el.appendChild(li);
    return;
  }
  for (const item of items) {
    const li = document.createElement("li");
    renderItem(li, item);
    el.appendChild(li);
  }
}

/** Resolve markdown hrefs to framework passage paths (relative to framework root). */
export function normalizeFrameworkPath(href, basePath = "") {
  let h = String(href || "").trim();
  if (!h) return { kind: "empty", path: "" };
  if (/^(https?:|mailto:)/i.test(h)) {
    return { kind: "external", href: h };
  }
  h = h.replace(/^\.\//, "");
  if (h.startsWith("framework/")) h = h.slice("framework/".length);
  if (basePath && (h.includes("../") || h.startsWith("./"))) {
    const baseDir = basePath.includes("/")
      ? basePath.slice(0, basePath.lastIndexOf("/"))
      : "";
    const parts = [...baseDir.split("/").filter(Boolean), ...h.split("/")];
    const stack = [];
    for (const p of parts) {
      if (p === "." || p === "") continue;
      if (p === "..") stack.pop();
      else stack.push(p);
    }
    h = stack.join("/");
  }
  return { kind: "passage", path: h };
}

function basenamePath(path) {
  const p = String(path || "").replace(/\\/g, "/").trim();
  const parts = p.split("/").filter(Boolean);
  return parts[parts.length - 1] || p;
}

function renderRefChips(refsCsv) {
  const paths = String(refsCsv || "")
    .split(",")
    .map((s) => s.trim())
    .filter(Boolean);
  if (!paths.length) return "";
  const chips = paths
    .map((path) => {
      const label = basenamePath(path);
      return (
        `<button type="button" class="lemo-ref-chip" data-passage="${escapeHtml(path)}" ` +
        `title="${escapeHtml(path)}">${escapeHtml(label)}</button>`
      );
    })
    .join("");
  return `<span class="lemo-ref-chips">${chips}</span>`;
}

function formatInline(raw) {
  const text = String(raw ?? "");
  const re =
    /\[([^\]]+)\]\(([^)]+)\)|`([^`]+)`|_\(refs:\s*([^)]+)\)_|\(refs:\s*([^)]+)\)/g;
  const parts = [];
  let last = 0;
  let m;
  while ((m = re.exec(text))) {
    if (m.index > last) parts.push(escapeHtml(text.slice(last, m.index)));
    if (m[1] != null) {
      const label = escapeHtml(m[1]);
      const href = String(m[2] || "").trim();
      if (/^(https?:|mailto:)/i.test(href)) {
        parts.push(
          `<a class="lemo-md-ext" href="${escapeHtml(href)}" target="_blank" rel="noopener noreferrer">${label}</a>`
        );
      } else {
        parts.push(
          `<button type="button" class="lemo-md-link" data-passage="${escapeHtml(href)}" title="Open framework passage">${label}</button>`
        );
      }
    } else if (m[3] != null) {
      const code = m[3];
      if (
        /\.md(?:#|$)/i.test(code) ||
        code.startsWith("framework/") ||
        /^(part-|dimensions\/|phases\/|templates\/|overview\/)/i.test(code)
      ) {
        parts.push(
          `<button type="button" class="lemo-ref-chip" data-passage="${escapeHtml(code)}" title="${escapeHtml(code)}">${escapeHtml(basenamePath(code))}</button>`
        );
      } else {
        parts.push(`<code>${escapeHtml(code)}</code>`);
      }
    } else if (m[4] != null || m[5] != null) {
      parts.push(renderRefChips(m[4] || m[5]));
    }
    last = m.index + m[0].length;
  }
  if (last < text.length) parts.push(escapeHtml(text.slice(last)));
  return parts.join("").replace(/\s+(<\/span>)/g, "$1");
}

/** Drop leaked prose / unfinished nodes from Mermaid source. */
export function sanitizeMermaidSource(raw) {
  const lines = String(raw || "").split("\n");
  const out = [];
  for (const line of lines) {
    const t = line.trim();
    if (/^#{1,6}\s/.test(t)) break;
    if (/^[-*]\s+#{1,6}\s/.test(line)) break;
    if (/^[-*]\s/.test(line) && /_\(refs:/.test(line) && !/^\s{2}/.test(line)) break;
    if (/_\(refs:/.test(line)) {
      // Truncated node label with citation splice — drop this line
      break;
    }
    out.push(line);
  }
  while (out.length) {
    const last = out[out.length - 1];
    const opens = (last.match(/\[/g) || []).length;
    const closes = (last.match(/\]/g) || []).length;
    const quotes = (last.match(/"/g) || []).length;
    if (opens > closes || quotes % 2 === 1 || /_\(refs:/.test(last)) {
      out.pop();
      continue;
    }
    break;
  }
  let body = out.join("\n").trimEnd();
  const openSub = (body.match(/\bsubgraph\b/g) || []).length;
  const closeEnd = (body.match(/^\s*end\s*$/gm) || []).length;
  for (let i = closeEnd; i < openSub; i += 1) {
    body += "\n  end";
  }
  return body.trim();
}

function sectionSlug(title) {
  return String(title || "")
    .toLowerCase()
    .replace(/[^a-z0-9]+/g, "-")
    .replace(/^-|-$/g, "");
}

/** Minimal markdown → HTML (headings, lists, fences, links, artefact folds). */
export function renderMarkdown(md, opts = {}) {
  if (!md) return '<p class="lemo-empty">No content.</p>';
  const artefact = Boolean(opts.artefact);
  const lines = String(md).split("\n");
  const out = [];
  let inFence = false;
  let fenceLang = "";
  let fenceBuf = [];
  let listOpen = false;
  let listClass = "lemo-md-list";
  let section = "";
  let foldOpen = false;
  let metaBuf = [];
  let metaCollecting = false;
  let sawTitle = false;

  const closeList = () => {
    if (listOpen) {
      out.push("</ul>");
      listOpen = false;
    }
  };

  const closeFold = () => {
    if (foldOpen) {
      closeList();
      out.push("</div></details>");
      foldOpen = false;
    }
  };

  const flushMeta = () => {
    if (!metaBuf.length) {
      metaCollecting = false;
      return;
    }
    out.push(
      '<details class="lemo-artefact-meta"><summary>Document details</summary><ul class="lemo-md-list lemo-meta-list">'
    );
    for (const row of metaBuf) {
      out.push(`<li>${formatInline(row)}</li>`);
    }
    out.push("</ul></details>");
    metaBuf = [];
    metaCollecting = false;
  };

  const openSectionFold = (title, openByDefault) => {
    closeFold();
    const slug = sectionSlug(title);
    const openAttr = openByDefault ? " open" : "";
    out.push(
      `<details class="lemo-artefact-fold lemo-fold-${slug}"${openAttr}>` +
        `<summary class="lemo-fold-summary">${formatInline(title)}</summary>` +
        `<div class="lemo-fold-body">`
    );
    foldOpen = true;
    section = slug;
  };

  const flushFence = () => {
    closeList();
    let body = fenceBuf.join("\n");
    if (fenceLang === "mermaid") {
      body = sanitizeMermaidSource(body);
      if (body.trim()) {
        const block =
          `<pre class="lemo-code-block lemo-mermaid" data-mermaid="1">${escapeHtml(body)}</pre>`;
        if (artefact) {
          closeFold();
          out.push(
            `<details class="lemo-artefact-fold lemo-fold-diagram"><summary class="lemo-fold-summary">Diagram</summary><div class="lemo-fold-body">${block}</div></details>`
          );
        } else {
          out.push(block);
        }
      }
    } else {
      out.push(`<pre class="lemo-code-block">${escapeHtml(body)}</pre>`);
    }
    fenceBuf = [];
    fenceLang = "";
    inFence = false;
  };

  /** Truncated framework excerpts often leak ## / refs into an open mermaid fence. */
  const mermaidLeakedMarkdown = (line) => {
    const t = String(line || "");
    if (/^#{1,6}\s/.test(t.trim())) return true;
    if (/^[-*]\s+#{1,6}\s/.test(t)) return true;
    if (/^[-*]\s/.test(t) && /_\(refs:/.test(t) && !/^\s{2}/.test(t)) return true;
    if (/^\*\*[^*]+\*\*:/.test(t.trim())) return true;
    return false;
  };

  const isMetaBullet = (line) =>
    /^[-*] \**(id|type|sensitivity|created|schema|generator)\**:/i.test(line);

  for (const line of lines) {
    if (line.startsWith("```")) {
      if (inFence) {
        flushFence();
      } else {
        if (metaCollecting) flushMeta();
        closeList();
        inFence = true;
        fenceLang = line.slice(3).trim().toLowerCase();
      }
      continue;
    }
    if (inFence) {
      if (fenceLang === "mermaid" && mermaidLeakedMarkdown(line)) {
        flushFence();
        // fall through — treat this line as normal markdown
      } else {
        fenceBuf.push(line);
        continue;
      }
    }
    if (line.startsWith("# ")) {
      if (metaCollecting) flushMeta();
      closeList();
      closeFold();
      sawTitle = true;
      metaCollecting = artefact;
      out.push(`<h3 class="lemo-artefact-title">${formatInline(line.slice(2))}</h3>`);
    } else if (line.startsWith("## ")) {
      if (metaCollecting) flushMeta();
      closeList();
      const title = line.slice(3).trim();
      const slug = sectionSlug(title);
      section = slug;
      if (artefact) {
        // Gaps hero open; Framework / Situation / empty Covered stay collapsed.
        const openDefault =
          slug === "gaps" || slug === "recommendations";
        openSectionFold(title, openDefault);
      } else {
        closeFold();
        out.push(`<h4 class="lemo-section-${slug}">${formatInline(title)}</h4>`);
      }
    } else if (line.startsWith("### ")) {
      if (metaCollecting) flushMeta();
      closeList();
      out.push(`<h5>${formatInline(line.slice(4))}</h5>`);
    } else if (artefact && sawTitle && metaCollecting && isMetaBullet(line)) {
      metaBuf.push(line.replace(/^[-*] /, ""));
    } else if (/^[-*] /.test(line)) {
      if (metaCollecting) flushMeta();
      let item = line.replace(/^[-*] /, "");
      const italicWrapped = /^_(.*)_$/s.test(item.trim());
      if (italicWrapped) item = item.trim().replace(/^_|_$/g, "");
      const isCallout =
        italicWrapped ||
        /no local repo|not bound|none yet|no framework|no gaps yet/i.test(item);
      if (!listOpen) {
        listClass = "lemo-md-list";
        if (section === "gaps") listClass += " lemo-gap-list";
        else if (section === "recommendations") listClass += " lemo-rec-list";
        else if (section.includes("framework")) listClass += " lemo-md-list-secondary";
        else if (section.startsWith("covered")) listClass += " lemo-md-list-callout";
        out.push(`<ul class="${listClass}">`);
        listOpen = true;
      }
      let liClass = "";
      if (section === "gaps") liClass = ' class="lemo-gap-item"';
      else if (section === "recommendations") liClass = ' class="lemo-rec-item"';
      else if (isCallout) liClass = ' class="lemo-callout-item"';
      const unboundCovered =
        section.startsWith("covered") &&
        /no local repo|not bound|none yet|unbound/i.test(item);
      if (unboundCovered) {
        out.push(
          `<li class="lemo-callout-item lemo-covered-unbound">` +
            `<span>${formatInline(item)}</span> ` +
            `<button type="button" class="lemo-text-link" data-bind-repo="1">Bind repo</button>` +
            `</li>`
        );
      } else {
        out.push(`<li${liClass}>${formatInline(item)}</li>`);
      }
    } else if (line.trim() === "") {
      // Blank markdown lines are structural only — CSS margins own vertical rhythm.
      if (metaCollecting && metaBuf.length) flushMeta();
      closeList();
    } else {
      if (metaCollecting) flushMeta();
      closeList();
      const trimmed = line.trim();
      const italicWrapped = /^_(.*)_$/s.test(trimmed);
      if (italicWrapped) {
        const inner = trimmed.replace(/^_|_$/g, "");
        const unboundCovered =
          String(section || "").startsWith("covered") &&
          /no local repo|not bound|none yet|unbound/i.test(inner);
        if (unboundCovered) {
          out.push(
            `<p class="lemo-callout lemo-covered-unbound">` +
              `<span>${formatInline(inner)}</span> ` +
              `<button type="button" class="lemo-text-link" data-bind-repo="1">Bind repo</button>` +
              `</p>`
          );
        } else {
          out.push(`<p class="lemo-callout">${formatInline(inner)}</p>`);
        }
      } else {
        out.push(`<p>${formatInline(line)}</p>`);
      }
    }
  }
  if (inFence) flushFence();
  if (metaCollecting) flushMeta();
  closeList();
  closeFold();
  return out.join("");
}

function mermaidFallback(el, raw, reason) {
  const pre = document.createElement("pre");
  pre.className = "lemo-code-block lemo-mermaid-fallback";
  pre.textContent = raw;
  const note = document.createElement("p");
  note.className = "lemo-mermaid-note";
  note.textContent =
    reason ||
    "Mermaid could not render this diagram — showing source. Copy into a Mermaid viewer if needed.";
  el.replaceWith(pre);
  pre.insertAdjacentElement("afterend", note);
}

let mermaidInitialized = false;

/** Replace mermaid fence placeholders with live diagrams; fall back on parse errors. */
export async function hydrateMermaid(rootEl) {
  if (!rootEl) return;
  const waitForMermaid = async () => {
    if (window.mermaid?.run) return true;
    for (let i = 0; i < 40; i += 1) {
      await new Promise((r) => setTimeout(r, 50));
      if (window.mermaid?.run) return true;
    }
    return false;
  };

  const pres = rootEl.querySelectorAll('pre.lemo-mermaid[data-mermaid="1"]');
  if (!pres.length) return;

  if (!(await waitForMermaid())) {
    pres.forEach((pre) => {
      const note = document.createElement("p");
      note.className = "lemo-mermaid-note";
      note.textContent =
        "Mermaid diagram (viewer not loaded). Copy the block above into a Mermaid tool.";
      pre.insertAdjacentElement("afterend", note);
    });
    return;
  }

  if (!mermaidInitialized) {
    try {
      window.mermaid.initialize({
        startOnLoad: false,
        securityLevel: "loose",
        suppressErrorRendering: true,
        theme: "neutral",
        flowchart: { htmlLabels: true, curve: "basis" },
      });
      mermaidInitialized = true;
    } catch {
      pres.forEach((pre) =>
        mermaidFallback(pre, pre.textContent || "", "Could not initialize Mermaid.")
      );
      return;
    }
  }

  const runnable = [];
  for (const pre of [...pres]) {
    const raw = sanitizeMermaidSource(pre.textContent || "");
    if (!raw) {
      pre.remove();
      continue;
    }
    const div = document.createElement("div");
    div.className = "mermaid lemo-mermaid-live";
    div.setAttribute("data-original", raw);
    div.textContent = raw;
    pre.replaceWith(div);

    let ok = true;
    try {
      if (typeof window.mermaid.parse === "function") {
        const parsed = window.mermaid.parse(raw);
        if (parsed && typeof parsed.then === "function") await parsed;
      }
    } catch {
      ok = false;
      mermaidFallback(div, raw, "Diagram syntax error — showing Mermaid source.");
    }
    if (ok) runnable.push(div);
  }

  if (!runnable.length) return;

  try {
    const result = window.mermaid.run({ nodes: runnable });
    if (result && typeof result.then === "function") await result;
  } catch {
    runnable.forEach((div) => {
      if (div.isConnected) {
        mermaidFallback(
          div,
          div.getAttribute("data-original") || div.textContent || "",
          "Mermaid could not render this diagram — showing source."
        );
      }
    });
  }

  rootEl.querySelectorAll(".mermaid").forEach((node) => {
    const errText = node.textContent || "";
    if (/Syntax error in text/i.test(errText) || node.querySelector(".error-icon")) {
      const raw =
        node.getAttribute("data-original") ||
        node.querySelector("text")?.textContent ||
        "(invalid mermaid)";
      mermaidFallback(node, raw, "Diagram syntax error — showing Mermaid source.");
    }
  });
}

export function coverageClass(status) {
  const s = (status || "abstain").toLowerCase();
  if (s === "covered") return "lemo-badge-covered";
  if (s === "partial") return "lemo-badge-partial";
  return "lemo-badge-abstain";
}

export function persist(key, value) {
  try {
    localStorage.setItem(key, JSON.stringify(value));
  } catch {
    /* ignore */
  }
}

export function load(key, fallback = null) {
  try {
    const raw = localStorage.getItem(key);
    if (raw == null) return fallback;
    return JSON.parse(raw);
  } catch {
    return fallback;
  }
}
