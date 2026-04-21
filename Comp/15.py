# Recursive function to compute nth Fibonacci number
def fibonacci(n):
    if n == 0:
        return 0
    elif n == 1:
        return 1
    else:
        return fibonacci(n - 1) + fibonacci(n - 2)

# Accept input from user
n = int(input("Enter the number of terms: "))

# Display Fibonacci series
print("Fibonacci series:")
for i in range(n):
    print(fibonacci(i), end=" ")