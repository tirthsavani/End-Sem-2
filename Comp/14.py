# Function to find pairs with given sum
def find_pairs(numbers, target):
    pairs = []
    seen = set()

    for num in numbers:
        complement = target - num
        if complement in seen:
            pairs.append((complement, num))
        seen.add(num)

    return pairs

# Accept input from user
user_input = input("Enter integers separated by spaces: ")
numbers = list(map(int, user_input.split()))

target = int(input("Enter the target sum: "))

# Process and display result
result = find_pairs(numbers, target)
print("Pairs with given sum:", result)