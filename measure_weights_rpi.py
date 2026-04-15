import serial
import threading
import time

# Use the absolute hardware path to be safe
open_scale = serial.Serial('/dev/ttyAMA0', 9600, timeout=1)

"""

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


# 2. Start reading thread
read_thread = threading.Thread(target=read_from_openscale, daemon=True)
read_thread.start()
"""

# 1. Flush buffers to clear "junk" data
open_scale.reset_input_buffer()
open_scale.reset_output_buffer()

print("\n--- OpenScale Bridge Active ---")
time.sleep(1) # Give the thread a second to start

try:
    while True:
        # read from open scale, print data
        data = open_scale.read(open_scale.in_waiting).decode('utf-8', errors='ignore')
        print(data, end='', flush=True)
        # read
        user_input = input("") 
        if user_input:
            open_scale.write((user_input + '\n').encode('utf-8'))
except KeyboardInterrupt:
    print("\nClosing...")
    open_scale.close()