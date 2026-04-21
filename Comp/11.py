# Function to calculate sum of even numbers
def sum_of_evens(numbers):
    return sum(num for num in numbers if num % 2 == 0)

# Accept input from user
user_input = input("Enter integers separated by spaces: ")
numbers = list(map(int, user_input.split()))

# Process and display result
result = sum_of_evens(numbers)
print("Sum of even numbers:", result)