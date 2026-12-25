import time
n = int(input("Number : "))
a,b = 0,1
for _ in range(n):
    print(a,end=" ",flush=True)
    a,b = b, a+b
    time.sleep(0.3)
print()