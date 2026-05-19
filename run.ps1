# Run the agent with the project virtual environment (not system Python).
$Root = $PSScriptRoot
$Python = Join-Path $Root ".venv\Scripts\python.exe"

if (-not (Test-Path $Python)) {
    Write-Host "Virtual environment not found. Create it with:" -ForegroundColor Yellow
    Write-Host "  python -m venv .venv" -ForegroundColor Cyan
    Write-Host "  .\.venv\Scripts\pip install -r requirements.txt" -ForegroundColor Cyan
    exit 1
}

if (-not (Test-Path (Join-Path $Root ".env"))) {
    Write-Host "Missing .env file. Copy .env.example to .env and set ANTHROPIC_API_KEY." -ForegroundColor Yellow
    exit 1
}

Set-Location $Root
& $Python (Join-Path $Root "agent.py") @args
