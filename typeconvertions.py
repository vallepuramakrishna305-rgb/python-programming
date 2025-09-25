# list to tuple
my_list = (1,2,3,4)
my_tuple = tuple(my_list)
print(my_tuple)
print(type(my_tule)) #output:(1,2,3,4)

# tuple to list 
my_tuple = list(5,6,7)
my_list = list(my_tuple)
print(my_list)    
print(tuple(my_list)) #output:[5,6,7]

# list to set
my_list = [1,2,2,3,3,4]
my_set = set(my_list)
print((my_set)) 
print(type(my_set)) # output:{1,2,3,4}

# set to list
my_set = {10,20,30}
my_list = list(my_set)
print(my_list)
print(type(my_list)) #output:[10,20,30]

#