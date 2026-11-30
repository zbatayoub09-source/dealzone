@echo off
setlocal
title ARTGEN CNC - Algorithm Studio
cd /d "%~dp0"

where py >nul 2>nul
if not errorlevel 1 (
    py -3 artgen_cnc.py
) else (
    where python >nul 2>nul
    if errorlevel 1 goto no_python
    python artgen_cnc.py
)

if errorlevel 1 goto run_error
exit /b 0

:no_python
echo.
echo Python 3 was not found.
echo Install Python 3 for Windows and enable "Add Python to PATH".
echo Then run START.bat again.
pause
exit /b 1

:run_error
echo.
echo ARTGEN CNC could not start. Read the error message above.
pause
exit /b 1
