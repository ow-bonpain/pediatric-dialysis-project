import serial
import threading

# Setup Serial (Ensure /dev/serial0 is correct for your Pi)
ser = serial.Serial('/dev/serial0', 9600, timeout=1)

def read_from_port(ser):
    while True:
        if ser.in_waiting > 0:
            # Read and print data from OpenScale
            line = ser.readline().decode('utf-8', errors='replace').strip()
            if line:
                print(f"\r[OpenScale]: {line}")
                print("Type command: ", end="", flush=True)

# Start a background thread to keep reading weights
thread = threading.Thread(target=read_from_port, args=(ser,), daemon=True)
thread.start()

print("--- OpenScale Interactive Bridge ---")
print("Type 'x' and press Enter to open the menu.")

try:
    while True:
        # Get user input from the terminal
        user_input = input("Type command: ")
        # Send to OpenScale + newline, encoded as bytes
        ser.write((user_input + '\n').encode('utf-8'))
except KeyboardInterrupt:
    print("\nExiting...")
    ser.close()