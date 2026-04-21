# Function to find prime factors of a number
def prime_factors(n):
    factors = []
    
    # Handle factor 2 separately
    while n % 2 == 0:
        factors.append(2)
        n //= 2
    
    # Check odd factors from 3 onwards
    i = 3
    while i * i <= n:
        while n % i == 0:
            factors.append(i)
            n //= i
        i += 2
    
    # If remaining n is a prime number > 2
    if n > 2:
        factors.append(n)
    
    return factors

# Accept input from user
num = int(input("Enter a number: "))

# Get prime factors and display result
result = prime_factors(num)
print("Prime factors:", result)