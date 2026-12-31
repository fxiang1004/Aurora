$ErrorActionPreference = "Stop"
$Root = Split-Path -Parent $MyInvocation.MyCommand.Path
$ExistingEnv = Join-Path (Split-Path -Parent $Root) ".env"
$TargetEnv = Join-Path $Root ".env"
if (!(Test-Path $TargetEnv) -and (Test-Path $ExistingEnv)) { Copy-Item $ExistingEnv $TargetEnv; Write-Host "Reused existing District Core .env credentials." }
if (!(Test-Path $TargetEnv)) {
    Copy-Item (Join-Path $Root ".env.example") $TargetEnv
    Write-Warning "Created .env from .env.example. Add your existing Gemini and Langfuse keys to .env, then run this script again."
    exit 1
}
Set-Location $Root
$Python = Join-Path $Root ".venv\Scripts\python.exe"
if (!(Test-Path $Python)) {
    py -m venv .venv
    if ($LASTEXITCODE -ne 0) { throw "Failed to create virtual environment." }
}
& $Python -m pip install --upgrade pip
if ($LASTEXITCODE -ne 0) { throw "Failed to upgrade pip." }
& $Python -m pip install -r requirements.txt
if ($LASTEXITCODE -ne 0) { throw "Failed to install dependencies from requirements.txt." }
& $Python -m streamlit run app.py
if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }
