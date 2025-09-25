num1 = int(input("Enter first integer:"))
num2 = int(input("Enter first integer:"))

#Bitwise AND
bitwise_and = num1 & num2

#bitwise OR
bitwise_or = num1 | num2

#Bitwise XOR 
bitwise_XOR = num1 ^ num2

#Bitwise NOT
bitwise_not_num1=~num1
bitwise_not_num2=~num2

#Bitwise left shift 
left_shift_num1 = num1

#Bitwise right shift 
right_shift_num1 = num1 >> 2

print(f"\n Bitwise AND of {num1} & {num2} = {bitwise_and}")
print(f"\n Bitwise OR of {num1} | {num2} = {bitwise_or}")
print(f"\n Bitwise XOR of {num1} ^ {num2} = {bitwise_XOR}") 
print(f"\n Bitwise NOT of ~{num1} = {bitwise_not_num1}")
print(f"\n Bitwise NOT of ~{num2} = {bitwise_not_num2}")
print(f"\n Bitwise Left Shift of {num1} << 1 = {left_shift_num1}")
print(f"\n Bitwise Right Shift of {num1} >> 2 = {right_shift_num1}")











