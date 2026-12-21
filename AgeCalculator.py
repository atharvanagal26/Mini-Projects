from datetime import date
year = int(input("Birth Year : "))
age = date.today().year - year
print("You are ",age,"Years old")
print("100 years old in ",year+100)