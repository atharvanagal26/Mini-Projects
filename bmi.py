kg = float(input("Weight kg : "))
cm = float(input("Height cm : "))
bmi = kg / (cm / 100) ** 2
print("BMI : ",round(bmi,1))
if bmi < 18.5: print("Low")
elif bmi <25 : print("Normal")
elif bmi < 30 : print("High")
else: print("Very High")