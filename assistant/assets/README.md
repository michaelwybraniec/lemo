# Lemo brand assets

**Canonical logo (swap this file):** [`lemo.png`](./lemo.png)

Everything that shows the mark should reference this directory — replace `lemo.png` in place when you update the brand; no path changes needed.

| File | Used by | Notes |
|------|---------|--------|
| `lemo.png` | README (`./assets/lemo.png`), docs, packaging | Full logo — **swap here** |
| `lemo-icon-256.png` | MCP `Implementation.icons` | Small PNG for stdio clients; keep ≤256² |

## After swapping `lemo.png`

Regenerate the MCP icon (macOS):

```bash
sips -z 256 256 assistant/assets/lemo.png --out assistant/assets/lemo-icon-256.png
```

Or any tool that writes a 256×256 PNG to `lemo-icon-256.png`. Then restart `lemo-mcp` / reload MCP.

## Code resolution

`lemo.branding` loads from `assistant/assets/` (override with `LEMO_ASSETS_DIR`).  
Fallback: repo-root `assets/lemo.png` if the assistant copy is missing.
