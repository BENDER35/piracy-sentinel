# Compila un ejecutable Windows con PyInstaller.
# Uso:  powershell -ExecutionPolicy Bypass -File .\build\build_windows.ps1
$ErrorActionPreference = "Stop"
Set-Location (Join-Path $PSScriptRoot "..")

$Version = if ($env:VERSION) { $env:VERSION } else { "1.0.0" }
$Name = "piracy-sentinel-$Version-windows-x86_64"

python -m pip install --quiet --upgrade pyinstaller
python -m PyInstaller --clean --noconfirm --onefile `
  --name $Name `
  --add-data "data/indicators.json;data" `
  --hidden-import sqlite3 `
  piracy_sentinel.py

Write-Host "Ejecutable: dist\$Name.exe"
& "dist\$Name.exe" self-test
