@echo off
cd /d "%~dp0"
python ney.py
if errorlevel 1 pause
