@echo off
setlocal
where py.exe >nul 2>&1
if not errorlevel 1 (
    py -3 "%~dp0sysmon" %*
    exit /b
)
where python.exe >nul 2>&1
if not errorlevel 1 (
    python "%~dp0sysmon" %*
    exit /b
)
echo Please install Python 3.9 or later from python.org, or use the Windows x64 release.
pause
exit /b 1
