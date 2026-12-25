word = "Code"
g = ""
while set(word) - set(g):
    g += input("Guess : ")
    print(*[c if c in g else "_" for c in word])
print("You Win!")