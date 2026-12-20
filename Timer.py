import time
sec = int(input("Enter Sec : "))
for i in range(sec,0,-1):
    print("T-Minus ",i)
    time.sleep(1)
print("LiftOFF")