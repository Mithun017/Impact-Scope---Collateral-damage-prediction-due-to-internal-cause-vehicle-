import asyncio
import json
import random
import sys

try:
    import websockets
except ImportError:
    print("Please install websockets: pip install websockets")
    sys.exit(1)

# Base Coordinates
LAT = 13.0827
LON = 80.2707

async def stream_telemetry():
    uri = "ws://127.0.0.1:8000/ws/telemetry"
    async with websockets.connect(uri) as websocket:
        
        drive_time = 0.1
        crash_timer = 0
        speed = 40.0
        
        while True:
            # Simulate Telemetry Data
            # Normal Accelerometer (Gravity is around 1G, ~9.8m/s^2)
            gx = random.uniform(-0.1, 0.1)
            gy = random.uniform(-0.1, 0.1)
            gz = random.uniform(0.9, 1.1)

            temp = random.uniform(85.0, 95.0)
            noise = random.uniform(20.0, 35.0)
            
            speed += random.uniform(-2, 2)
            if speed < 0: speed = 0
            
            curr_lat = LAT + (random.uniform(-0.0001, 0.0001) * speed)
            curr_lon = LON + (random.uniform(-0.0001, 0.0001) * speed)

            # Introduce a crash event every 30 seconds for demonstration
            crash_timer += 1
            if crash_timer > 25:
                print("SIMULATING CRASH EVENT!")
                gx = random.uniform(5.0, 20.0)
                gy = random.uniform(5.0, 20.0)
                speed = 0 # sudden stop
                crash_timer = 0

            payload = {
                "temp": round(temp, 2),
                "noise": round(noise, 2),
                "time": round(drive_time, 2),
                "speed": round(speed, 2),
                "gx": round(gx, 2),
                "gy": round(gy, 2),
                "gz": round(gz, 2),
                "lat": round(curr_lat, 6),
                "lon": round(curr_lon, 6),
            }

            print(f"📡 Sending Edge Telemetry -> {payload}")
            await websocket.send(json.dumps(payload))
            
            # Wait for backend broadcast purely to flush buffers
            try:
                msg = await asyncio.wait_for(websocket.recv(), timeout=0.1)
            except asyncio.TimeoutError:
                pass
                
            drive_time += 0.05
            await asyncio.sleep(1)

if __name__ == "__main__":
    asyncio.run(stream_telemetry())
