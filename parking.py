vehicle = input("Enter vehicle type: ")
hours = int(input("Enter parking hours: "))

if vehicle == "Two-wheeler":
    fee = hours * 20
elif vehicle == "Four-wheeler":
    fee = hours * 50
elif vehicle == "Heavy vehicle":
    fee = hours * 100
else:
    fee = 0
    print("Invalid vehicle type")

print("Vehicle Type:", vehicle)
print("Parking Hours:", hours)
print("Parking Fee: Rs.", fee)