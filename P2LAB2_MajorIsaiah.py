# Isaiah Major
# December 12, 2026
# P2LAB2 - Vehicle MPG Dictionary
# This program calculates the gallons of gas needed
# to drive a selected vehicle a specified distance.

# Pseudocode:
# Create a dictionary containing vehicles and their MPG
# Get and display the dictionary keys
# Ask the user to select a vehicle
# Display the MPG of the selected vehicle
# Ask the user how many miles they will drive
# Calculate gallons needed by dividing miles by MPG
# Display gallons needed to two decimal places

vehicles = {
    "Camaro": 18.21,
    "Prius": 52.36,
    "Model S": 110,
    "Silverado": 26
}

keys = vehicles.keys()

print(keys)
print()

vehicle = input("Enter a vehicle to see its mpg: ")

mpg = vehicles[vehicle]

print(f"The {vehicle} gets {mpg} mpg.")
print()

miles = float(input(f"How many miles will you drive the {vehicle}? "))

gallons = miles / mpg

print(f"{gallons:.2f} gallons of gas are needed.")