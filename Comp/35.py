from functools import reduce

# Function to find maximum using reduce
def find_max(numbers):
    return reduce(lambda a, b: a if a > b else b, numbers)

# Accept input from user
user_input = input("Enter integers separated by spaces: ")
numbers = list(map(int, user_input.split()))

# Call function and display result
result = find_max(numbers)
print("Maximum number in the list:", result)