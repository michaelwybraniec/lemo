#!/usr/bin/env bash
# Lemo native install — macOS (007). Does NOT write Claude Desktop config.
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
cd "$ROOT"

echo "Lemo native install (macOS)"
echo "Assistant root: $ROOT"
echo "Framework (RO expected): $(cd "$ROOT/.." && pwd)/framework"

if ! command -v python3 >/dev/null 2>&1; then
  echo "error: python3 not found" >&2
  exit 1
fi

PY=python3
if [[ -d "$ROOT/.venv" ]]; then
  # shellcheck disable=SC1091
  source "$ROOT/.venv/bin/activate"
  PY=python
else
  echo "Creating .venv ..."
  python3 -m venv "$ROOT/.venv"
  # shellcheck disable=SC1091
  source "$ROOT/.venv/bin/activate"
  PY=python
fi

"$PY" -m pip install -U pip
"$PY" -m pip install -e ".[mcp,dev]"

echo
echo "OK. Run MCP stdio server with:"
echo "  source .venv/bin/activate && lemo-mcp"
echo "Paste the Claude Desktop snippet from docs/install.md (document-only; this script does not edit Desktop)."
echo "Cloud disclosure: Anthropic cloud may receive prompts/passages; local LLM not required (15.6)."
