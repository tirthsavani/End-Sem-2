# Function to remove duplicate words while preserving order
def remove_duplicates(sentence):
    words = sentence.split()
    seen = set()
    result = []

    for word in words:
        if word not in seen:
            seen.add(word)
            result.append(word)

    return result

# Accept input from user
sentence = input("Enter a sentence: ")

# Process and display result
unique_words = remove_duplicates(sentence)
print("Sentence without duplicate words:", " ".join(unique_words))