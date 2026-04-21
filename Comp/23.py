# Function to remove duplicates while preserving order
def remove_duplicates(numbers):
    unique_list = []
    seen = set()

    for num in numbers:
        if num not in seen:
            seen.add(num)
            unique_list.append(num)

    return unique_list

# Create a list with repeated elements
numbers = [1, 2, 3, 2, 4, 5, 1, 6, 3, 7]

# Call function and display result
result = remove_duplicates(numbers)
print("Original list:", numbers)
print("List after removing duplicates:", result)