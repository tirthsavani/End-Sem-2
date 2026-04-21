# Function to check length of name
def long_name(name):
    return len(name) > 5

# Accept input from user
user_input = input("Enter names separated by spaces: ")
names = user_input.split()

# Use filter() to get names with length > 5
filtered_names = list(filter(long_name, names))

# Display result
print("Names with length greater than 5:", filtered_names)