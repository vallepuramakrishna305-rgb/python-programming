import array 
numbers=array.array('i',[1,2,3,4,5])
print(numbers) #output: array ('i',[1,2,3,4,5])

#create float array
import array 
floats=array.array('f',[1.1,2.2,3.3])
print(floats) #output:('f',[1.1000562,2.000005522,3.00065225])

#operations on array

#accessing on array
import array
num=array.array('i',[10,20,30,40,50])
print(num[0]) #output: 10
print(num[2]) #output: 20
print(num[-1]) #output: 40

#slicing Arrays

#import array 
nums=array.array('i',[10,20,30,40,50])
print(nums[1:4]) #output:array('i',[10,20,30,40,50])
print(num[::-1]) #output:array('i',[50,40,30,20,10])

#adding elements

#num=array.array('i',[1,2,3])
num.append (4)
print(nums) #output:array('i'[1,2,3,4])

#insert at specific index---,insert(index,value)
num.insert(1,10)
print(nums)

#rem              
# oving elements
num.remove(10)
print(nums)

#remove element by index 
del num[0]
print(num)



#basic operation on arrays
print(len(numbers))
print(sum(numbers))
print(max(numbers))
print(min(numbers))
