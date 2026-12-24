import random,time
coin = ["Heads","Tails"]
for i in range(1,6):
    print("Flip ",i,random.choice(coin))
    time.sleep(0.5)