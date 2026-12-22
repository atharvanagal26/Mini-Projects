a = int(input("a : "))
b = int(input("b : "))
op = input("Enter Operator(+,-,*,/) : ")
if op == "+": r = a+b
if op == "-": r = a-b
if op == "*": r = a*b
if op == "/": r = a/b
print(a,op,b," = ",r)