# Function to find second largest number
def second_largest(numbers):
    unique_numbers = list(set(numbers))  # remove duplicates
    
    if len(unique_numbers) < 2:
        return None  # not enough elements
    
    unique_numbers.sort()
    return unique_numbers[-2]

# Accept input from user
user_input = input("Enter numbers separated by spaces: ")
numbers = list(map(int, user_input.split()))

# Call function and display result
result = second_largest(numbers)

if result is not None:
    print("Second largest number:", result)
else:
    print("Not enough unique elements to find second largest number.")