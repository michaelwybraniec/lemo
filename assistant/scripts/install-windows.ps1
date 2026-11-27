# Lemo native install — Windows (007). Does NOT write Claude Desktop config.
# Prefer WSL2 + install-linux.sh when using Docker Desktop on Windows.
$ErrorActionPreference = "Stop"
$Root = Split-Path -Parent $PSScriptRoot
if (-not $Root) { $Root = (Resolve-Path (Join-Path $PSScriptRoot "..")).Path }
Set-Location $Root

Write-Host "Lemo native install (Windows)"
Write-Host "Assistant root: $Root"
$Framework = Join-Path (Split-Path -Parent $Root) "framework"
Write-Host "Framework (RO expected): $Framework"
Write-Host "Note: For Docker on Windows, prefer WSL2 and docs/install.md Docker section."

$py = Get-Command python -ErrorAction SilentlyContinue
if (-not $py) { $py = Get-Command python3 -ErrorAction SilentlyContinue }
if (-not $py) { throw "python not found (need 3.11+)" }

$venv = Join-Path $Root ".venv"
if (-not (Test-Path $venv)) {
  Write-Host "Creating .venv ..."
  & $py.Source -m venv $venv
}

$pip = Join-Path $venv "Scripts\pip.exe"
$python = Join-Path $venv "Scripts\python.exe"
& $python -m pip install -U pip
& $pip install -e ".[mcp,dev]"

$LemoMcp = Join-Path $venv "Scripts\lemo-mcp.exe"

Write-Host ""
Write-Host "OK. Run MCP stdio server with:"
Write-Host "  .\.venv\Scripts\Activate.ps1; lemo-mcp"
Write-Host ""
Write-Host "Paste into Claude Desktop / Cursor MCP config (document-only — this script does not write client config):"
Write-Host @"
{
  "mcpServers": {
    "lemo": {
      "command": "$LemoMcp",
      "args": [],
      "env": {
        "LEMO_FRAMEWORK_PATH": "$Framework"
      }
    }
  }
}
"@
Write-Host ""
Write-Host "Cloud disclosure: Anthropic cloud may receive prompts/passages; local LLM not required (15.6)."
