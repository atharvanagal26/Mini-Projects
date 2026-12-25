import random
ball = ["Yes","No","May be","Ask Again"]
for _ in range(3):
    input("Ask Question : ")
    print("Ball : ",random.choice(ball))