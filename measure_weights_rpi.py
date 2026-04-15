import serial
import threading
import time

# Use the absolute hardware path to be safe
ser = serial.Serial('/dev/ttyAMA0', 9600, timeout=1)

def read_from_openscale():
    while True:
        try:
            if ser.in_waiting > 0:
                data = ser.read(ser.in_waiting).decode('utf-8', errors='ignore')
                # Using sys.stdout.write is cleaner for threads
                print(data, end='', flush=True)
        except Exception as e:
            print(f"Read error: {e}")
            break

# 1. Flush buffers to clear "junk" data
ser.reset_input_buffer()
ser.reset_output_buffer()

# 2. Start reading thread
read_thread = threading.Thread(target=read_from_openscale, daemon=True)
read_thread.start()

print("\n--- OpenScale Bridge Active ---")
time.sleep(1) # Give the thread a second to start

# 3. Force exit the menu if it's stuck there
print("Attempting to exit menu...")
ser.write(b'x\n') 

try:
    while True:
        # On Pi, input() can be messy with threads printing. 
        # Just hit Enter if you don't see weight data.
        user_input = input("") 
        if user_input:
            ser.write((user_input + '\n').encode('utf-8'))
except KeyboardInterrupt:
    print("\nClosing...")
    ser.close()