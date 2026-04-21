# Function to count even and odd numbers
def count_even_odd(numbers):
    even_count = 0
    odd_count = 0

    for num in numbers:
        if num % 2 == 0:
            even_count += 1
        else:
            odd_count += 1

    return even_count, odd_count

# Create a list of integers
numbers = [10, 15, 22, 33, 40, 55, 60]

# Call function and display results
even, odd = count_even_odd(numbers)
print("List:", numbers)
print("Number of even elements:", even)
print("Number of odd elements:", odd)