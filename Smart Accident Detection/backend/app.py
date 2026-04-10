import json
import asyncio
from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import os

from .ml_engine import MLEngine

app = FastAPI(title="Smart Accident Detection Backend")

# Allow CORS for local dev
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

frontend_path = os.path.join(os.path.dirname(__file__), '..', 'frontend')
app.mount("/static", StaticFiles(directory=frontend_path), name="static")

ml = MLEngine()

class ConnectionManager:
    def __init__(self):
        self.active_connections = []

    async def connect(self, websocket: WebSocket):
        await websocket.accept()
        self.active_connections.append(websocket)

    def disconnect(self, websocket: WebSocket):
        self.active_connections.remove(websocket)

    async def broadcast(self, message: str):
        for connection in self.active_connections:
            try:
                await connection.send_text(message)
            except Exception:
                pass

manager = ConnectionManager()

# Global State
class SystemState:
    def __init__(self):
        self.emergency_mode = False
        self.cancel_task = None

state = SystemState()

@app.get("/")
async def root():
    return FileResponse(os.path.join(frontend_path, "index.html"))

@app.websocket("/ws/telemetry")
async def telemetry_endpoint(websocket: WebSocket):
    await manager.connect(websocket)
    try:
        while True:
            data_str = await websocket.receive_text()
            payload = json.loads(data_str)
            
            # Data from Edge
            temp = payload.get("temp", 90.0)
            noise = payload.get("noise", 30.0)
            drive_time = payload.get("time", 2.0)
            speed = payload.get("speed", 40.0)
            gx = payload.get("gx", 0.0)
            gy = payload.get("gy", 0.0)
            gz = payload.get("gz", 1.0)
            lat = payload.get("lat", 0.0)
            lon = payload.get("lon", 0.0)
            
            # Call Gemini AI Async
            analysis = await ml.analyze_telemetry(payload)
            risk_score = analysis.get("risk", "LOW")
            severity = analysis.get("severity", "SAFE")
            
            result = {
                "telemetry": payload,
                "risk": risk_score,
                "severity": severity,
                "status": "NORMAL"
            }
            
            # Trigger Emergency Protocol if crash
            if severity in ["MODERATE", "CRITICAL"] and not state.emergency_mode:
                state.emergency_mode = True
                result["status"] = "EMERGENCY_TRIGGERED"
                state.cancel_task = asyncio.create_task(sos_countdown_routine(lat, lon, severity))
                
            elif state.emergency_mode:
                result["status"] = "COUNTDOWN_ACTIVE"
            
            await manager.broadcast(json.dumps(result))
            
    except WebSocketDisconnect:
        manager.disconnect(websocket)

@app.post("/api/cancel_sos")
async def cancel_sos():
    if state.emergency_mode and state.cancel_task:
        state.cancel_task.cancel()
        state.emergency_mode = False
        await manager.broadcast(json.dumps({"status": "SOS_CANCELED"}))
        return {"msg": "SOS Canceled successfully"}
    return {"msg": "No active SOS"}

async def sos_countdown_routine(lat, lon, severity):
    try:
        # Simulate the 10-second countdown before dispatch
        await asyncio.sleep(10)
        
        # If not canceled, dispatch!
        print("*"*50)
        print(f"🚨 DISPATCHING EMERGENCY SERVICES 🚨")
        print(f"Location: {lat}, {lon}")
        print(f"Severity: {severity}")
        print("Mock API Call to Twilio Complete")
        print("*"*50)
        
        # Reset mode
        state.emergency_mode = False
        await manager.broadcast(json.dumps({"status": "SOS_DISPATCHED", "msg": "Help is on the way!"}))
    except asyncio.CancelledError:
        print("SOS Task Canceled by User directly - False Alarm Prevented.")
        pass
