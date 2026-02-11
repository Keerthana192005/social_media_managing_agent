<#
run_demo.ps1

Creates a virtualenv (if missing), installs requirements, and runs app.py.
Run from the project root in PowerShell.
#>

param()

Write-Host "Running Social Media Manager Agent demo..."

$root = Split-Path -Parent $MyInvocation.MyCommand.Path
Set-Location $root

if (-Not (Test-Path -Path .venv)) {
    Write-Host "Creating virtualenv .venv..."
    python -m venv .venv
}

Write-Host "Setting execution policy for this session..."
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope Process -Force

Write-Host "Activating virtualenv..."
. .venv\Scripts\Activate.ps1

Write-Host "Installing requirements (if any)..."
pip install -r requirements.txt

Write-Host "Running demo (app.py)..."
python app.py

Write-Host "Demo finished."
