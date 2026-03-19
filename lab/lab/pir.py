from gpiozero import MotionSensor
from signal import pause
from time import sleep

# GPIO 17 (BCM) is used by default
# gpiozero handles the pull-down resistor internally
pir = MotionSensor(17)

print("Warming up PIR sensor...")
# Note: Most PIR sensors have a physical warmup, 
# but gpiozero is ready to listen immediately.
sleep(15) 

print("PIR ready")

def motion_detected():
    print("Motion detected")

def no_motion():
    print("No motion")

# Assign functions to events (The "Declarative" way)
pir.when_motion = motion_detected
pir.when_no_motion = no_motion

# Keeps the program running to listen for events
pause()