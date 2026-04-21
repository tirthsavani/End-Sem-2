# Function to count word frequencies
def word_frequency(sentence):
    words = sentence.lower().split()  # normalize to lowercase
    freq = {}

    for word in words:
        freq[word] = freq.get(word, 0) + 1

    return freq

# Accept input from user
sentence = input("Enter a sentence: ")

# Get word frequencies and display result
result = word_frequency(sentence)
print("Word frequencies:", result)