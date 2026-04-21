# Function to check if a number is prime
def is_prime(n):
    if n <= 1:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True

# Function using higher-order function (filter)
def find_primes(numbers):
    return list(filter(is_prime, numbers))

# Accept input from user
user_input = input("Enter integers separated by spaces: ")
numbers = list(map(int, user_input.split()))

# Process and display result
result = find_primes(numbers)
print("Prime numbers in the list:", result)