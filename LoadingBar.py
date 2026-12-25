import time
for i in range(11):
    bar = "." * i + "-" * (10 - i)
    print(f"\r[{bar}] {i * 10}%",end="")
    time.sleep(0.3)
print("\nDone")