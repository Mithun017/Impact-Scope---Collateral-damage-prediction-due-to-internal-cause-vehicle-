@echo off
cd /d "%~dp0"
echo Starting the AI Fleet System Dashboard in 3 seconds...
timeout /t 3 /nobreak >nul
start Main.html
