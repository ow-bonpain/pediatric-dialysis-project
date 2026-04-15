import serial
import threading
import sys

# Initialize Serial: /dev/serial0 is the primary UART on the Raspberry Pi
# 9600 matches your Arduino setup
ser = serial.Serial('/dev/serial0', 9600, timeout=1)

def read_from_openscale():
    """Background function to constantly read data from OpenScale"""
    while True:
        if ser.in_waiting > 0:
            # Read the byte, decode to string, and print
            data = ser.read(ser.in_waiting).decode('utf-8', errors='ignore')
            print(data, end='', flush=True)

# Start the reading thread so it runs in the background
read_thread = threading.Thread(target=read_from_openscale, daemon=True)
read_thread.start()

print("--- OpenScale Bridge Active (Raspberry Pi) ---")
print("Type 'x' and press Enter to open menu.")

try:
    while True:
        # Get input from the keyboard
        user_input = input()
        
        # Send the input to OpenScale
        # We add \n because the OpenScale expects a newline to process commands
        ser.write((user_input + '\n').encode('utf-8'))

except KeyboardInterrupt:
    print("\nClosing connection...")
    ser.close()