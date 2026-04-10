@echo off
cd /d "%~dp0"
echo ==================================================
echo Starting ImpactScope Smart Accident Detection
echo ==================================================

echo Installing Python Requirements...
pip install fastapi uvicorn websockets -q

start "ImpactScope Backend" cmd /c "uvicorn backend.app:app --reload --host 127.0.0.1 --port 8000"
timeout /t 3 /nobreak >nul

start "Vehicle Telemetry Simulator" cmd /c "python edge\main.py"
echo Backend and Simulator Running. 
echo Opening Dashboard...
start http://127.0.0.1:8000
