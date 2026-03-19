from gpiozero import OutputDevice, DigitalInputDevice
from time import sleep, time

# Pin Mapping (BCM)
s0 = OutputDevice(23)
s1 = OutputDevice(24)
s2 = OutputDevice(27)
s3 = OutputDevice(22)
out_pin = DigitalInputDevice(17)

# Setup: Frequency scaling = 20%
s0.on()
s1.off()

def get_frequency():
    """Counts pulses on the OUT pin for 0.1 seconds"""
    count = 0
    start_time = time()
    while time() - start_time < 0.1:
        # wait_for_active/inactive is more efficient than a 'while' loop
        if out_pin.wait_for_active(timeout=0.1):
            count += 1
            out_pin.wait_for_inactive(timeout=0.1)
    return count

def read_color():
    # Red Filter: S2=Low, S3=Low
    s2.off(); s3.off()
    sleep(0.1)
    red = get_frequency()

    # Blue Filter: S2=Low, S3=High
    s2.off(); s3.on()
    sleep(0.1)
    blue = get_frequency()

    # Green Filter: S2=High, S3=High
    s2.on(); s3.on()
    sleep(0.1)
    green = get_frequency()

    return red, green, blue

print("TCS3200 Color Sensor Initialized")
print("--------------------------------")

try:
    while True:
        r, g, b = read_color()
        print(f"R: {r} | G: {g} | B: {b}")

        # Basic logic: The lowest frequency usually indicates the strongest color 
        # (depending on your specific sensor module calibration)
        if r > g and r > b:
            print("Detected Color: RED")
        elif g > r and g > b:
            print("Detected Color: GREEN")
        elif b > r and b > g:
            print("Detected Color: BLUE")
        else:
            print("Detected Color: UNKNOWN")

        print("-" * 20)
        sleep(1)

except KeyboardInterrupt:
    print("\nShutting down...")