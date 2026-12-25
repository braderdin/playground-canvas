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

"%PY_BIN%" "%~dp0app\server.py"
pause
