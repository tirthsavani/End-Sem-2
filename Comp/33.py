# Function to calculate total and average
def sum_avg(marks):
    total = sum(marks)
    average = total / len(marks)
    return total, average

# Accept marks of five subjects from the user
marks = []
for i in range(5):
    mark = float(input(f"Enter marks for subject {i+1}: "))
    marks.append(mark)

# Call function and display result
total, average = sum_avg(marks)
print("Total marks:", total)
print("Average marks:", average)