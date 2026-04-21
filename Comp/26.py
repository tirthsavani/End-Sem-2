# Function to count frequency of elements
def count_frequency(elements):
    freq = {}
    for item in elements:
        freq[item] = freq.get(item, 0) + 1
    return freq

# Create a list
data = [1, 2, 2, 3, 4, 1, 2, 5, 3, 1]

# Call function and display result
result = count_frequency(data)
print("List:", data)
print("Element frequencies:", result)