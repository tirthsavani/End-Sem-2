
def is_prime(n):
    if n <= 1:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True

def remove_primes(numbers):
    return list(filter(lambda x: not is_prime(x), numbers))

user_input = input("Enter integers separated by spaces: ")
numbers = list(map(int, user_input.split()))

result = remove_primes(numbers)
print("List after removing prime numbers:", result)