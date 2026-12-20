import random
secret = random.randint(1,20)
guess = 0
while guess != secret:
    guess = int(input("GUESS : "))
    if guess < secret : print("HIGHER")
    if guess > secret : print("LOWER")
print("YOU WIN!")