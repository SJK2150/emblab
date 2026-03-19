from RPLCD.gpio import CharLCD
from RPi import GPIO
import time

# We still use RPLCD because it handles the LCD protocol perfectly.
# Using GPIO.BCM keeps it consistent with gpiozero pin numbering.
lcd = CharLCD(
    numbering_mode=GPIO.BCM,
    cols=16,
    rows=2,
    pin_rs=25,
    pin_e=24,
    pins_data=[23, 17, 18, 22]
)

def main():
    try:
        lcd.clear()
        
        # Line 1: Basic string writing
        lcd.write_string("Hello World!")
        
        # Line 2: Moving the cursor (Row, Column) - 0-indexed
        lcd.cursor_pos = (1, 0)
        lcd.write_string("GPIOZero Ready")
        
        print("Displaying message for 10 seconds...")
        time.sleep(10)

    except KeyboardInterrupt:
        pass
    finally:
        # Proper cleanup
        lcd.clear()
        lcd.close()

if __name__ == "__main__":
    main()