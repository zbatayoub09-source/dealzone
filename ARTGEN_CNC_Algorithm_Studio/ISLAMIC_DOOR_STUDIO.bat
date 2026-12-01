@echo off
setlocal
title ARTGEN CNC - Islamic Door Studio
cd /d "%~dp0"
where py >nul 2>nul
if not errorlevel 1 (
    py -3 islamic_door_studio.py
) else (
    where python >nul 2>nul
    if errorlevel 1 goto no_python
    python islamic_door_studio.py
)
if errorlevel 1 goto run_error
exit /b 0
:no_python
echo Python 3 was not found. Install Python 3 and enable Add Python to PATH.
pause
exit /b 1
:run_error
echo Islamic Door Studio could not start. Check the error above.
pause
exit /b 1
