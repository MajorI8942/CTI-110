# Isaiah Major
# December 12, 2026
# P2LAB1 - Circle Calculations
# This program calculates the diameter, circumference,
# and area of a circle using a radius entered by the user.

# Pseudocode:
# Import the math module
# Ask the user to enter the radius
# Calculate the diameter
# Calculate the circumference
# Calculate the area
# Display the formatted results

import math

radius = float(input("What is the radius of the circle? "))

diameter = 2 * radius
circumference = 2 * math.pi * radius
area = math.pi * radius ** 2

print()
print(f"The diameter of the circle is {diameter:.1f}")
print(f"The circumference of the circle is {circumference:.2f}")
print(f"The area of the circle is {area:.3f}")