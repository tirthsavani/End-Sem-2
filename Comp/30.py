# Function to calculate power
def calculate_power(base, exponent):
    return base ** exponent

# Accept input from user
base = float(input("Enter the base: "))
exponent = int(input("Enter the exponent: "))

# Call function and display result
result = calculate_power(base, exponent)
print(f"{base} raised to the power {exponent} is:", result)