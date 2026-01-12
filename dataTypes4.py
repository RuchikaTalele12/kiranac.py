# #5 jan 2025
# todays agenda
# >list
# >indexing and slicing
# >methods

#----------------------------------------------
'''
list : # it is comma separated elements within[]
var=[v1,v2,v3]
it is ordered ,changeable(mutable), heterogeneous collection of 
elements where duplicates are allowed
ex;
fruits = ['apple', 'banana', 'cherry', 'apple']
print(type(fruits))    #<class 'list'>
numbers = [1, 2, 3, 4, 5]
mixed = [1, 'hello', 3.14, True]  
print(type(mixed))     #<class 'list'>
'''
#-------------------------------------------
# roll=[1,2,3,4,4]
# print(type(roll))

#immutable mutable ex

# num=100
# print(id(num))
# num=num+5
# print(num)
# print(id(num))

# name='vaibhav' 
# name.replace('j','b')
# print(name)

# numbers = [10,20,30,40]
# print(id(numbers))

# # Example of mutable list
# fruits = ["apple", "banana", "mango"]
# fruits[1] = "orange"       # banana → orange  # Change an item
# fruits.append("grapes")    # Add a new item
# fruits.remove("apple")     # Remove an item
# print(fruits)              # Output: ['orange', 'mango', 'grapes']


'''
how to access element from list
1.indexing-if u want to access single elements from list
var[index]
ex:
numbers=[10,20,30,40]
print(numbers[2])
num=numbers[0]
print(num**2)

2.slicing-if u want to access multiple elements from list
var[SI:EI:SV]     #SI=START INDEX, EI=END INDEX , SV=STEP Value
ex:
num=[10,20,30,40,50,60,70]
num[2:4:1]

num=[10,20,30,40,50,60,70]
print(num[2:4:1])
print(num[2:-3:1])
print(num[0:-2:2])
print(num[-1:-4:-5])
'''
#nested list
# num=[10,20,30,40,[11,22,33,[1,2,3,4,5],44,55,66],50,60,70]
# print(num[2])
# print(num[-2])
# print(num[-5])
# print(num[5])
# print(num[4][1])
# print(num[4][5])
# print(num[-4][-5])
# print(num[4][3][2])
# print(num[-1:-4:-1])
# print(num[1:6:2])
# print(num[4][:3])
# print(num[4][:3])
# print(num[4][-1:-4:-1])
# print(num[4][3][-2:-5:-1])

# #6 jan 26
# todays agenda
# list 
# methods

# student=['pranav','vijay','arun','sujay',
#          ['kunal','kiran',['om','rahul','bhushan','rameshwaram'],
#           'vaibhav'],'pavan','ram','sham']

# print(student[-4])

'''
iterable='collecton of multiple elements
#how to add data into list
1.append - i
var.append(obj)
ex:
l=[11,22,33,44,55]
l.append(66)
print(l)

-------------------------
2.insert -predefined
var.insert(index,obj)
ex:
numbers=[10,20,30,40,50]
numbers.insert(3,40)
print(numbers)

---------------------
3.extend
var.extend(iterable)
ex:
l=[11,22,33,44,55]
m=[66,77,88]
l.extend(m)
print(l)

ex2:
l=[11,22,33,44,55]
name='ruc'
l.extend(name)
print(l)
'''
# num=[10,20,30,40,[11,22,33,[1,2,3,4,5],44,55,66],50,60,70]
# num.append(80)
# num.insert(6,51)
# num[4].append(77)
# num.insert(1,11)
# num.insert(5,41)
# num[6][3].insert(2,22)
# num[6][3].append(6)
# print(num)

'''
update:
indexing:
var[index]=u value
ex:
l=[11,22,33,44,55,66]
l[2]=33
print(l)

slicing
var[si:ei:sv]=iterable
ex:
l=[11,22,33,44,55,66]
l[2:-3:1]=[22,33]
print(l)
'''
'''
how to delete data:
remove():
ex:
var.remove(val)
l=[12,22,34,56]
l.remove(22)
print(l)

------------
pop()
var.pop(index-no)
ex:
l=[12,22,34,56]
l.pop(-2)
print(l)

ex2:
pass=['we,er,wt,qw,qw]
failed=['cd','ds','ss']
passed.append(failed.pop(1))
print(pass)
print(failed)
------------
clear()
ex:
l=[2,3,4,5,6,7]
l.clear()
print(l)

------------
del()
del var[index]
del var[si:ei:sv]
ex1:
l=[2,3,4,5,6,7]
del l[0]
print(l)

ex2:
l=[11,22,33,44,55]
del l[1:-1:1]
print(l)

'''
# index:
# l=[11,22,33,44,55]
# print(l.index(22))
