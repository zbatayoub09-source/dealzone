@echo off
title ARTGEN CNC - Algorithm Studio
cd /d "%~dp0"
where py >nul 2>nul
if %errorlevel%==0 (py -3 artgen_cnc.py) else (python artgen_cnc.py)
if errorlevel 1 (
 echo.
 echo Python 3 is required. Install it and enable Add Python to PATH.
 pause
)
