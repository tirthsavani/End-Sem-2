# Function to check if a number is prime
def is_prime(n):
    if n <= 1:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True

# Accept input from user
num = int(input("Enter an integer: "))

# Call function and display result
result = is_prime(num)

if result:
    print(f"{num} is a prime number")
else:
    print(f"{num} is not a prime number")