my_list =[1,2,3,4]
my_tuple = tuple(my_list)
print(my_tuple)
print(type(my_tuple))

 # tuple to list:

#list to set (Rremove Duplicates)
my_list =[1,2,2,3,3,4]
my_set = set(my_list)
print(my_set)
print(type(my_set))

#set to list:
my_set ={10,20,30}
my_list =list(my_set)
print(my_list)

# Dictionary to list of key:
student ={'name':'john','age':20,'grade':'A'}
keys_list = list(student.keys())
print(keys_list)

#Dictionary to ist of values:
student ={'name':'john','age':20,'grade':'A'}
values_list = list(student.values())
print(values_list)

#Dictionary to list of items(tuples of key_value pairs)
student ={'name':'john','age':20}
items_list = list(student.items())
print(items_list)

import array 
numbers = array.array('i',[1,2,3,4,5,])
print (numbers)

import array 
floats = array.array('f',[1.1,2.2,3.3])
print (floats)

import array
num = array.array('i'[1,2,3,4,5])
nums.insert(1,10)
print(nums)

# removing elements:
import array
nums = array.array('i'[1,2,3])
