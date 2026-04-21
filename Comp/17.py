# Function to check voting eligibility
def check_voting_eligibility(age):
    if age >= 18:
        return "Eligible to vote"
    else:
        return "Not eligible to vote"

# Accept input from user
age = int(input("Enter your age: "))

# Call function and display result
result = check_voting_eligibility(age)
print(result)