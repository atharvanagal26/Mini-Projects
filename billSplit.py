bill = float(input("Bill : "))
tip = float(input("Tip % : "))
people = int(input("People : "))
total = bill + bill * tip / 100
each = round(total / people,2)
print("Total : ",total)
print("Each Pays : ",each)