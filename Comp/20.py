# Function to calculate sum of elements
def calculate_sum(numbers):
    total = 0
    for num in numbers:
        total += num
    return total

# Accept input from user
user_input = input("Enter numbers separated by spaces: ")
numbers = list(map(int, user_input.split()))

# Call function and display result
result = calculate_sum(numbers)
print("Sum of all elements:", result)