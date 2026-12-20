import time
try:
    while True:
        now = time.strftime("%H:%M:%S")
        print(f"\rTIME : {now}", end="", flush=True)
        time.sleep(1)
except KeyboardInterrupt:
    print("\nClock stopped.")