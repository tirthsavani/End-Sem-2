# Function to count character frequency
def char_frequency(text):
    freq = {}
    for ch in text:
        freq[ch] = freq.get(ch, 0) + 1
    return freq

# Accept input from user
user_input = input("Enter a string: ")

# Call function and display result
result = char_frequency(user_input)
print("Character frequencies:", result)