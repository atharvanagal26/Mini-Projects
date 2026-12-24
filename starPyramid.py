row = int(input("Rows : "))
for i in range(1,row+1):
    stars = "*" * (2* i-1)
    print(stars.center(row * 2))