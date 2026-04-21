# Function to compute factorial of a number
def factorial(n):
    if n == 0 or n == 1:
        return 1
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result

# Function using higher-order function (map)
def factorial_list(numbers):
    return list(map(factorial, numbers))

# Accept input from user
user_input = input("Enter non-negative integers separated by spaces: ")
numbers = list(map(int, user_input.split()))

# Process and display result
result = factorial_list(numbers)
print("Factorials of the numbers:", result)