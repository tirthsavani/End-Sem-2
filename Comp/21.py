# Function to find maximum and minimum
def find_max_min(numbers):
    if not numbers:
        raise ValueError("List is empty")

    max_val = numbers[0]
    min_val = numbers[0]

    for num in numbers:
        if num > max_val:
            max_val = num
        if num < min_val:
            min_val = num

    return max_val, min_val

# Create a list of numbers
numbers = [10, 25, 3, 78, 45, 6, 89, 12]

# Call function and display results
maximum, minimum = find_max_min(numbers)
print("List:", numbers)
print("Maximum value:", maximum)
print("Minimum value:", minimum)