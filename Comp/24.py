# Function to compute squares of numbers
def square_list(numbers):
    squared = []
    for num in numbers:
        squared.append(num ** 2)
    return squared

# Accept input from user
user_input = input("Enter numbers separated by spaces: ")
numbers = list(map(int, user_input.split()))

# Call function and display result
result = square_list(numbers)
print("Original list:", numbers)
print("Squared list:", result)