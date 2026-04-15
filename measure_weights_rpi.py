import serial
import time
import sys

# Configure the serial port
# '/dev/serial0' is the default alias for the primary UART on Pi
ser = serial.Serial(
    port='/dev/serial0',
    baudrate=9600,
    parity=serial.PARITY_NONE,
    stopbits=serial.STOPBITS_ONE,
    bytesize=serial.EIGHTBITS,
    timeout=1
)

print("--- OpenScale Bridge Active (Python) ---")
print("Type commands and press Enter to send to OpenScale.")

try:
    while True:
        # Check if OpenScale sent data
        if ser.in_waiting > 0:
            # Read the line and decode from bytes to string
            line = ser.readline().decode('utf-8', errors='replace').rstrip()
            print(f"Weight Data: {line}")

        # Optional: Sending commands to OpenScale (like 'x' for menu)
        # Note: In a real script, you'd likely use an input thread or specific triggers
        # This is a simple non-blocking check for keyboard input
        # (For simple testing, we'll just focus on reading)
        
except KeyboardInterrupt:
    print("\nClosing Serial Port...")
    ser.close()
