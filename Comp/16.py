# Recursive function to compute factorial
def factorial(n):
    if n < 0:
        raise ValueError("Factorial is not defined for negative numbers")
    if n == 0 or n == 1:
        return 1
    return n * factorial(n - 1)

# Accept input from user
n = int(input("Enter a non-negative integer: "))

# Compute and display result
try:
    result = factorial(n)
    print(f"Factorial of {n} is:", result)
except ValueError as e:
    print("Error:", e)