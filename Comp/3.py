# Function to reverse each word in a sentence
def reverse_words(sentence):
    words = sentence.split()
    reversed_words = [word[::-1] for word in words]
    return " ".join(reversed_words)

# Accept input from user
sentence = input("Enter a sentence: ")

# Process and display result
result = reverse_words(sentence)
print("Sentence with each word reversed:", result)