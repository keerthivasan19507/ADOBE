"""Day 4: five beginner conditional and loop exercises."""

# 1. Check whether a number is even or odd.
n = int(input("1) Enter a number: "))
print("Even" if n % 2 == 0 else "Odd")

# 2. Find the greater of two numbers.
a = int(input("\n2) Enter first number: "))
b = int(input("Enter second number: "))
print("Greater:", max(a, b))

# 3. Check whether a number is positive, negative or zero.
n = int(input("\n3) Enter a number: "))
if n > 0:
    print("Positive")
elif n < 0:
    print("Negative")
else:
    print("Zero")

# 4. Print numbers from 1 to 10.
print("\n4) Numbers from 1 to 10:")
for i in range(1, 11):
    print(i, end=" ")
print()

# 5. Calculate the sum from 1 to n.
n = int(input("\n5) Enter a positive whole number: "))
total = 0
for i in range(1, n + 1):
    total += i
print("Sum:", total)
