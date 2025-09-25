# Initialize sum
total_sum = 0

# Ask how many numbers to sum
n = int(input("How many positive integers do you want to sum? "))

print(f"Please enter {n} positive integers:")

for i in range(n):
    num = int(input(f"Enter positive integer #{i+1}: "))
    # Check if the number is positive
    if num > 0:     
        total_sum += num
    else:
        print("That's not a positive integer. Please enter a positive number.")
        # You can handle it better by repeating input here if you want

print(f"The sum of the positive integers you entered is: {total_sum}")
