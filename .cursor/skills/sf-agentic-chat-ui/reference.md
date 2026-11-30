# SF Agentic Chat UI — reference

## Inspiration (patterns, not clones)

- **Cursor Agent** — Composer + diff/artefact centre; tools secondary; calm mono/sans mix.
- **Linear** — Hairline chrome, strong type hierarchy, one focused panel.
- **Claude / ChatGPT** — Message thread + artefact canvas; citations as compact footnotes.
- **Perplexity** — Answer first, sources as chips.

## Citation rendering

Prefer:

```html
<span class="lemo-ref-chips">
  <button type="button" class="lemo-ref-chip" data-passage="…">01-understand-current-state.md</button>
</span>
```

Avoid inline:

```text
_(refs: part-07-implementation-and-roadmap/phases/01-understand-current-state.md, templates/…)_
```

## Gap card anatomy

```
[severity|section]  Short claim title
Supporting sentence (optional)
[chip] [chip]
```

Severity (when present): high = stronger left border; medium = default; low = muted.

## Stage matrix (chat-first)

| Stage | Chat shell | Memory | Drawer | Rail |
|-------|------------|--------|--------|------|
| await | Hero compose | hidden | hidden | hidden |
| scope | Thread + **inline scope card** | compact | closed (unless opened) | available |
| generate | Thread + **inline generate card** | compact | closed until generate | available |
| review | Chat hidden | compact | **Result open** (full width); Close → chat | available |

Relocated tools (map, unknowns, catalogue, journeys, templates, spine, sessions, repo, packet) live in **rail → drawer More** or ⌘K — never deleted.

## Copy tone

- Direct, operator voice (“Bind a repo to fill Covered”).
- No blame for expected empties.
- One sentence per guide step.
- Soft-confirm why: short rationale on the card, not a paragraph essay.
