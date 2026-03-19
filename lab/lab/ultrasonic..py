from gpiozero import DistanceSensor
from time import sleep

# Define the sensor with its trigger and echo pins
# max_distance=4 (meters) is standard for the HC-SR04
sensor = DistanceSensor(echo=24, trigger=23, max_distance=4)

print("Ultrasonic Sensor Initialized!")
print("------------------------------")

try:
    while True:
        # .distance returns a value between 0 and 1 (as a ratio of max_distance)
        # However, it's easier to use the raw meter value:
        dist_cm = sensor.distance * 100
        
        print(f"Distance: {dist_cm:.2f} cm")
        sleep(1)

except KeyboardInterrupt:
    print("\nMeasurement stopped by user")


#     VCC → 5V (Pin 2 or 4) ❌ NOT 3.3V

# GND → GND

# TRIG → GPIO23

# ECHO → GPIO24 via voltage divider

# Sensor facing an object within 2–400 cm