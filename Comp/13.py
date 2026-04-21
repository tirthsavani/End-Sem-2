# Function to find numbers with even number of digits
def even_digit_numbers(numbers):
    return [num for num in numbers if len(str(abs(num))) % 2 == 0]

# Accept input from user
user_input = input("Enter integers separated by spaces: ")
numbers = list(map(int, user_input.split()))

# Process and display result
result = even_digit_numbers(numbers)
print("Numbers with even number of digits:", result)