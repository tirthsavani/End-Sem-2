# Function to check if a number is a palindrome
def is_palindrome(n):
    return str(n) == str(n)[::-1]

# Function to return all palindrome numbers from a list
def find_palindromes(numbers):
    return [num for num in numbers if is_palindrome(num)]

# Accept input from user
user_input = input("Enter integers separated by spaces: ")
numbers = list(map(int, user_input.split()))

# Find palindrome numbers and display result
result = find_palindromes(numbers)
print("Palindrome numbers in the list:", result)