import random
faces = "1 2 3 4 5 6"
for _ in range(3):
    input("Press enter to roll ")
    n = random.randint(1,6)
    print("Rolled : ",n,faces[n-1])