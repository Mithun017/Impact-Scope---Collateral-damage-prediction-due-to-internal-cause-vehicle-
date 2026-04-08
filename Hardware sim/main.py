import dht
from machine import Pin
import time

dht_sensor = dht.DHT22(Pin(15))  
time.sleep(5)  

while True:
    try:
        dht_sensor.measure() 
        temp = dht_sensor.temperature()  
        humidity = dht_sensor.humidity() 
        
        if temp >= 20.0: 
            print("Temperature:", temp, "°C")
            print("Humidity:", humidity, "%")
            
            if temp > 50.7: 
                print("Warning: Engine is overheated!")
        
        else:
            print("Temperature below threshold:", temp, "°C. Sensor inactive.")
            print("Engine is fine.")
        
        time.sleep(5)  
        
    except OSError as e:
        print("Failed to read sensor. Retrying in 5 seconds...")
        time.sleep(5)  



