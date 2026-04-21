# Function to count vowels and consonants
def count_vowels_consonants(text):
    vowels = "aeiouAEIOU"
    vowel_count = 0
    consonant_count = 0

    for char in text:
        if char.isalpha():  # consider only letters
            if char in vowels:
                vowel_count += 1
            else:
                consonant_count += 1

    return vowel_count, consonant_count

# Accept input from user
user_input = input("Enter a string: ")

# Get counts and display result
vowels, consonants = count_vowels_consonants(user_input)
print("Number of vowels:", vowels)
print("Number of consonants:", consonants)