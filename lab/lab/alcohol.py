from gpiozero import DigitalInputDevice
from signal import pause
from time import sleep

alcohol_sensor = DigitalInputDevice(18, pull_up=False)

print("MQ-3 Alcohol Sensor Initialized")
print("Warming up sensor... (20 seconds)")
sleep(20)

def alert():
    print("️ Alcohol Detected!")

def clear():
    print("No alcohol detected")

alcohol_sensor.when_deactivated = alert
alcohol_sensor.when_activated = clear

print("Monitoring...")
pause()