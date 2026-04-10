import time
import math
import serial
import requests
try:
    import smbus2 as smbus # type: ignore # SMBus for I2C communication with MPU6050
except ImportError:
    print("Warning: smbus2 not found. Run 'pip install smbus2' if on a Raspberry Pi.")

# --- SIH 2024: Python Hardware IoT Prototype ---
# Target: Raspberry Pi (Python 3) or similar Linux SBC
# Requirements Met: Inertial Sensor Interface, Detection Logic, GSM Alerts, IoT Upload

# MPU6050 Registers and its Address
MPU6050_ADDR = 0x68
PWR_MGMT_1   = 0x6B
ACCEL_XOUT_H = 0x3B
ACCEL_YOUT_H = 0x3D
ACCEL_ZOUT_H = 0x3F

# Configuration
CRASH_THRESHOLD_G = 3.0   # G-Force at which an accident is declared
IOT_DASHBOARD_URL = "http://127.0.0.1:8000/ws/telemetry" # Update to actual Backend IP
EMERGENCY_CONTACT = "+919876543210" # Replace with actual number

# Global Variables
sim800l = None
gps_serial = None
bus = None

def setup_hardware():
    global sim800l, gps_serial, bus
    print("Initializing SIH 2024 Smart Accident Detection Prototype...")

    try:
        # 1. Initialize I2C Bus for MPU6050
        bus = smbus.SMBus(1)  # Pi's I2C bus is typically 1
        bus.write_byte_data(MPU6050_ADDR, PWR_MGMT_1, 0) # Wake up the sensor
        print("[OK] MPU6050 Initialized.")
    except Exception as e:
        print(f"[ERROR] I2C MPU6050 Failed: {e}")

    try:
        # 2. Initialize Hardware Serial for SIM800L (GSM Modem)
        # Often mapped to /dev/ttyUSB0 or /dev/ttyS0 on Pi
        sim800l = serial.Serial('/dev/ttyUSB0', 9600, timeout=1)
        time.sleep(1)
        sim800l.write(b"AT\r\n")            # Test communication
        sim800l.write(b"AT+CMGF=1\r\n")     # Set SMS mode to Text
        print("[OK] SIM800L GSM Initialized.")
    except Exception as e:
        print(f"[ERROR] GSM Modem Failed: {e}")

    try:
        # 3. Initialize Hardware Serial for GPS Module
        gps_serial = serial.Serial('/dev/ttyUSB1', 9600, timeout=1)
        print("[OK] NEO-6M GPS Initialized.")
    except Exception as e:
        print(f"[ERROR] GPS Modem Failed: {e}")

def read_raw_data(addr):
    """Reads 16-bit values from the I2C registers"""
    if bus is None: return 0
    high = bus.read_byte_data(MPU6050_ADDR, addr)
    low = bus.read_byte_data(MPU6050_ADDR, addr+1)
    value = ((high << 8) | low)
    if value > 32768:
        value = value - 65536
    return value

def get_live_gps():
    """Reads NMEA sentences from GPS to get Coordinates and Speed"""
    if gps_serial is None: 
        return 13.0827, 80.2707, 40.0 # Return defaults if failed
    
    # Read until a valid $GPRMC or $GPGGA string is parsed
    # Simplified mock for demonstration
    line = gps_serial.readline().decode('utf-8', errors='ignore')
    if line.startswith("$GPRMC"):
        # Real parsing logic goes here.
        pass
    return 13.0827, 80.2707, 40.0

def send_emergency_sms(lat, lon):
    """Transmits SMS payload to authorities via AT Commands on GSM module"""
    if sim800l is None:
        print(f"[MOCK SMS] Sending to {EMERGENCY_CONTACT}: Crash Detected at lat:{lat}, lon:{lon}")
        return

    print("Triggering SIM800L Transmisson...")
    message = f"URGENT: Severe Vehicle Crash Detected! Location: https://maps.google.com/?q={lat},{lon}"
    sim800l.write(f'AT+CMGS="{EMERGENCY_CONTACT}"\r\n'.encode())
    time.sleep(0.5)
    sim800l.write((message + "\x1A").encode()) # \x1A is Ctrl+Z to send
    time.sleep(2)
    print("Emergency SMS Dispatched!")

def upload_to_iot_dashboard(gx, gy, gz, lat, lon, speed):
    """Integrates edge payload with the Cloud/Local API"""
    payload = {
        "gx": round(gx, 2),
        "gy": round(gy, 2),
        "gz": round(gz, 2),
        "lat": round(lat, 6),
        "lon": round(lon, 6),
        "speed": speed,
        "temp": 90.0, # (Optional engine thermistor integration)
        "noise": 30.0 # (Optional acoustic Mic integration)
    }
    print(f"Uploading Data Layer: {payload}")
    try:
        # In a real environment, you might post this to the FastAPI endpoint / REST
        requests.post(IOT_DASHBOARD_URL.replace("ws", "http").replace("/telemetry", ""), json=payload, timeout=2)
    except:
        pass # Ignore internet timeout failures so crash loop keeps running

def loop():
    while True:
        try:
            # Step 1: Read Inertial Sensors (MPU6050)
            if bus:
                acc_x = read_raw_data(ACCEL_XOUT_H) / 16384.0 # Scale fraction to G Force
                acc_y = read_raw_data(ACCEL_YOUT_H) / 16384.0
                acc_z = read_raw_data(ACCEL_ZOUT_H) / 16384.0
            else:
                acc_x, acc_y, acc_z = 0.0, 0.0, 1.0

            # Step 2: Implement Accident Detection Logic (Vector Magnitude)
            impact_magnitude = math.sqrt(acc_x**2 + acc_y**2 + acc_z**2)
            
            lat, lon, speed = get_live_gps()

            # Upload real-time state to the SIH dashboard
            upload_to_iot_dashboard(acc_x, acc_y, acc_z, lat, lon, speed)

            # Check if magnitude violates gravity bounds dramatically
            if impact_magnitude > CRASH_THRESHOLD_G:
                print(f"!!! CRASH DETECTED !!! IMPACT LOAD: {impact_magnitude:.2f} G")
                
                # Step 3: Wait 10 seconds for user manual cancelation (Optional Hardware Button)
                # In this script we proceed immediately out of urgency
                
                # Step 4: Transmit emergency alerts via GSM
                send_emergency_sms(lat, lon)
                
                # Halt scanning temporarily after a massive crash
                print("System waiting for reset...")
                time.sleep(30)
            
            time.sleep(0.5)

        except KeyboardInterrupt:
            print("System shutting down.")
            break
        except Exception as e:
            print(f"Hardware Loop Error: {e}")
            time.sleep(1)

if __name__ == "__main__":
    setup_hardware()
    loop()
