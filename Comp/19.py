# Create a list of 10 elements
data = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

# Slicing operations
first_five = data[:5]
last_five = data[-5:]
index_2_to_7 = data[2:8]   # index 2 to 7 (8 is excluded)
alternate = data[::2]

# Display results
print("Original list:", data)
print("First 5 elements:", first_five)
print("Last 5 elements:", last_five)
print("Elements from index 2 to 7:", index_2_to_7)
print("Every alternate element:", alternate)