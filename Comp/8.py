# Function to filter numbers divisible by k
def divisible_by_k(numbers, k):
    return [num for num in numbers if num % k == 0]

# Accept input from user
user_input = input("Enter integers separated by spaces: ")
numbers = list(map(int, user_input.split()))

k = int(input("Enter the value of k: "))

# Process and display result
result = divisible_by_k(numbers, k)
print(f"Numbers divisible by {k}:", result)