# Get the range from the user
start = int(input("Enter the start of the range: "))
end = int(input("Enter the end of the range: "))

print(f"Even numbers between {start} and {end} are:")

for num in range(start, end + 1):
    if num % 2 == 0:
        print(num, end=' ')   
