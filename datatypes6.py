# 8 - jan -26
'''
set 
methods
tuple
frozenset
'''
# tuple

# it is comma sep values within()
# syntax:
# var=(v1,v2,v3,v4,v5

# it is ordered ,immutable,Hetrogeneous collection of elements ,
# where duplicates are allowed.

# numbers=(11,22,33,44)
# print(type(numbers))  #<class 'tuple'>

#indexing       var[index]
# print(numbers[-2])

#slicing var [si:ei:sv]
# print(numbers[1:-1:1])

# t1=(11,22,222,33,444)
# print(type(t1))


# t1=(11,22,33,44)
# t2=(1,2,3,4)
# t3=(111,22,33,444)
# print(f'id of t1 is {id(t1)}')
# print(f'id of t1 is {id(t2)}')
# print(f'id of t1 is {id(t3)}')


# #frozenset
# it is unorderd , immutable , heterogenous collection Of 
# immutable elements where duplicates are not allowed

# fs=frozenset({11,22,33,3.3,'kunal'})
# print(fs)
# print(type(fs))


fsl=frozenset({10,202,23,33})
fsl=frozenset({10,202,23,333,77})
print(fsl.intersection(fs1))