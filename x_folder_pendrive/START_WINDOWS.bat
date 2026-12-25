@echo off
title AI POCKET LAB (OFFLINE USB ENGINE)
cd /d "%~dp0"

set "PY_BIN=%~dp0runtime\python_win\python.exe"
if not exist "%PY_BIN%" (
    echo [RALAT] runtime\python_win\python.exe tidak ditemui!
    pause
    exit /b 1
)

echo ========================================================
echo   AI POCKET LAB - OFFLINE PORTABLE ENGINE (WINDOWS)
echo ========================================================
echo.

start "" /b cmd /c "timeout /t 3 /nobreak >nul && start http://127.0.0.1:18080"
"%PY_BIN%" "%~dp0app\server.py"
pause
