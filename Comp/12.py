# Function to remove vowels from a string
def remove_vowels(text):
    vowels = "aeiouAEIOU"
    return "".join(char for char in text if char not in vowels)

# Accept input from user
user_input = input("Enter a string: ")

# Process and display result
result = remove_vowels(user_input)
print("String after removing vowels:", result)