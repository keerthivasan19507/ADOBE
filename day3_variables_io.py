"""Day 3: variables, data types and input/output."""
name = input("Enter your name: ")
age = int(input("Enter your age: "))
height = float(input("Enter your height in metres: "))

print("\nYour details")
print("Name:", name, "| type:", type(name).__name__)
print("Age:", age, "| type:", type(age).__name__)
print("Height:", height, "| type:", type(height).__name__)
