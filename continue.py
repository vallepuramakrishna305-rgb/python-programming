#skip negative numbers
list1 = [1, -2, 3, -4, 5]
for num in list1:
    if num<0:
        continue
    print(num)




#skip multiple of 3
for i in range(1,11):
    if i % 3 == 0:
        continue
    print (i)
    