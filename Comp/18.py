import random

# Create a list of 10 random numbers (e.g., between 1 and 20)
numbers = [random.randint(1, 20) for _ in range(10)]

# Generate cubes of each number
cubes = [num ** 3 for num in numbers]

# Display results
print("Original list:", numbers)
print("Cubed list:", cubes)