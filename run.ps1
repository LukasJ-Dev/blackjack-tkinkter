if (!(Test-Path ".\.venv\Scripts\Activate.ps1")) {
    Write-Host "Creating virtual environment (.venv)..." -ForegroundColor Cyan
    python -m venv .venv
}
. .\.venv\Scripts\Activate.ps1
$srcPath = (Resolve-Path "src").Path
if ($env:PYTHONPATH) { $env:PYTHONPATH = "$srcPath;$env:PYTHONPATH" } else { $env:PYTHONPATH = $srcPath }
python -m blackjack_tk.app
