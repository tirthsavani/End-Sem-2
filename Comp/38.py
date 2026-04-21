# Program to accept only a valid positive integer

while True:
    try:
        num = int(input("Enter a positive integer: "))
        
        if num > 0:
            print("Valid input received:", num)
            break
        else:
            print("Error: Please enter a positive integer.")
    
    except ValueError:
        print("Error: Invalid input. Please enter a valid integer.")