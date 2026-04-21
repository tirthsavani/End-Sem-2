# Function to count vowels
def count_vowels(text):
    vowels = "aeiouAEIOU"
    count = 0

    for char in text:
        if char in vowels:
            count += 1

    return count

# Accept input from user
user_input = input("Enter a string: ")

# Call function and display result
result = count_vowels(user_input)
print("Number of vowels:", result)