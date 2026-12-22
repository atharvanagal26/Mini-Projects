from datetime import date
today = date.today()
ny = date(today.year + 1,1,1)
days = (ny - today).days
print("Days to New Year : ",days)
print("This is ",days * 24,"Hrs")