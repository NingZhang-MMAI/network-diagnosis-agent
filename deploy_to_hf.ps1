# Deploy this project to a Hugging Face Gradio Space.
# Prerequisites:
#   1. hf auth login   (or set HF_TOKEN)
#   2. Create the Space once: hf repo create network-diagnosis-agent --type space --space_sdk gradio
#   3. In Space Settings -> Secrets, add ANTHROPIC_API_KEY

param(
    [Parameter(Mandatory = $true)]
    [string]$Username
)

$ErrorActionPreference = "Stop"
$Root = $PSScriptRoot
$RepoId = "$Username/network-diagnosis-agent"
$Hf = Join-Path $Root ".venv\Scripts\hf.exe"

if (-not (Test-Path $Hf)) {
    Write-Host "Installing huggingface_hub CLI..." -ForegroundColor Yellow
    & (Join-Path $Root ".venv\Scripts\pip.exe") install -U "huggingface_hub[cli]"
    $Hf = Join-Path $Root ".venv\Scripts\hf.exe"
}

& $Hf auth whoami 2>&1 | Out-Null
if ($LASTEXITCODE -ne 0) {
    Write-Host "Not logged in. Run:  hf auth login" -ForegroundColor Red
    exit 1
}

Write-Host "Uploading to Space: $RepoId" -ForegroundColor Cyan
Set-Location $Root
& $Hf upload $RepoId . . --repo-type=space `
    --exclude ".venv/*" --exclude ".env" --exclude "__pycache__/*" `
    --exclude "workspace/*" --exclude ".git/*"

Write-Host ""
Write-Host "Done. Open: https://huggingface.co/spaces/$RepoId" -ForegroundColor Green
Write-Host "Add secret ANTHROPIC_API_KEY under Settings -> Repository secrets if you have not already." -ForegroundColor Yellow
