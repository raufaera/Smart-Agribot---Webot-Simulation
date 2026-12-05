@echo off
setlocal
cd /d "%~dp0"
python start.py --manual %*
if errorlevel 1 pause
