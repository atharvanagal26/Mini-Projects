import random
moves = ["rock", "paper", "scissors"]
you = moves.index(input("Your Move : "))
pc = random.randint(0,2)
print("PC : ",moves[pc])
res = (you-pc) % 3
print(["Draw", "Win", "Lose"][res])