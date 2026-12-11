import sys

name = input("What is your name? ")
print(f"Hello, {name}! Python is working.")
print("Python version:", sys.version.split()[0])

numbers = [1, 2, 3, 4, 5]
print("Sum of", numbers, "is", sum(numbers))