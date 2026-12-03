water = int(input("Enter water level: "))

if water == 0:
    print("Empty Tank")
elif water <= 25:
    print("Low Water")
elif water <= 75:
    print("Medium Water")
elif water < 100:
    print("High Water")
elif water == 100:
    print("Tank Full")
else:
    print("Invalid Water Level")
