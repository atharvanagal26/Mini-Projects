import random,string
char = string.ascii_letters + "@#$%&"
char += string.digits
length = int(input("LENGTH : "))
pwd = random.choices(char,k=length)
print("PASSWORD : ","".join(pwd))