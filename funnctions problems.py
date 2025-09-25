#1
a= int(input("enter a value:"))
b= int(input("enter b value:"))
def nul_number(a,b): 
    return a *  b
result = mul_number(a,b)
print(result)

#2
num = int(input("enter a num"))
def even(num):
    if num %2 ==0:
        print("even")
    else:
        print("odd")






#3
n1 = int(input("enter number"))
def factorial(n):
    result = 1 
    for i in range (1,n+1):
     result= i
    return result
print(factorial(n1))                    

#4
a= int(input("enter a value"))
b= int(input("enter b value"))
c= int(input("enter c value"))
def largest_of_three(a,b,c):
    if a>=b and a>=c:
        return a
    elif  b>=a and b>=c:
        return b 
    else:
        return c
print(largest_of_three(a,b,c))

#5
str("enter string")
def reverse_string(s):
    return s[::-1]
print(reverse_string('srt'))

#6
word = input("enter your name")
def count_vowels(word):
    vowels = "aeiouAEIOU" 
    count = 0
    for char in word:
        if char in vowels
        count += 1
        return count
print(cont_vowels("word")) 