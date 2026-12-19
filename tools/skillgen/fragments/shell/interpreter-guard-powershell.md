```powershell
if (-not (Test-Path nestiy-out\.nestiy_python)) {
    $NESTIY_PYTHON = $null
    $nestiyCmd = Get-Command nestiy -ErrorAction SilentlyContinue
    if ($nestiyCmd) {
        # The interpreter that owns the nestiy entry point sits next to it
        # (<env>\Scripts\python.exe for uv tool, pipx, and venv installs).
        $py = Join-Path (Split-Path $nestiyCmd.Source) "python.exe"
        if (Test-Path $py) { $NESTIY_PYTHON = $py }
    }
    if (-not $NESTIY_PYTHON) { $NESTIY_PYTHON = "python" }
    New-Item -ItemType Directory -Force -Path nestiy-out | Out-Null
    & $NESTIY_PYTHON -c "import sys; open('nestiy-out/.nestiy_python', 'w', encoding='utf-8').write(sys.executable)"
}
```
