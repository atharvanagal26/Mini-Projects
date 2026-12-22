import random,time
print("\033[92m]")
while True:
    row = random.choices("01  ",k=44)
    print("".join(row))
    time.sleep(0.08)