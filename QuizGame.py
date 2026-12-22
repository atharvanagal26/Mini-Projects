import random
score = 0
for _ in range(3):
    a = random.randint(2,100)
    b = random.randint(2,100)
    ans = int(input(f"{a} x {b} = "))
    if ans == a * b: score += 1
print("Score : ",score,"\3")