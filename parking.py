hours = int(input("Enter parking hours: "))

if hours <= 2:
    fee = hours * 30
elif hours <= 5:
    fee = (2 * 30) + (hours - 2) * 50
else:
    fee = (2 * 30) + (3 * 50) + (hours - 5) * 40

print("Total Parking Fee =", fee)
