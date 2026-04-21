# Function to find common elements
def find_common(list1, list2):
    return list(set(list1) & set(list2))

# Accept input from user
input1 = input("Enter elements of first list separated by spaces: ")
input2 = input("Enter elements of second list separated by spaces: ")

list1 = list(map(int, input1.split()))
list2 = list(map(int, input2.split()))

# Process and display result
common = find_common(list1, list2)
print("Common elements:", common)