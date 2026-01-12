# # 7-1-26
# # todays agenda
# set

# name='raj'
# print(sorted(name))

# no=[1,2,5,4,7,3]
# print(sorted(no))

# no=[1,2,5,4,7,3]
# print(sorted(no,reverse=True))

'''
set is a comma sep values within{}
syntax:
var={v1,v2,v3,v4.....}

'''
# roll={1,2,3,4,5,6,7,8}
# print(type(roll))   # <class 'set'>

#unordered:
# roll={1,2,3,4,5,6,7,8,9}
# print(roll)

#mutable
# roll={10,20,30,40}
# roll.add(40)
# print(roll)

#heterogeneous collection of immutable elements
#all fundamental dt , tuple , fs
# s1={11,3.3,True,'ruche',(11,22,33),(111,22,55)}
# print(s1)

#DNA
# s1={11,22,33,44,55,66,77,88,99}
# print(s1)

#add
# s={11,22,33}
# s.add(66)
# print(s)

#remove()
# s={11,22,33}
# s.remove(33)
# print(s)

#pop()
# s={11,22,33}
# print(s.pop())

#discard()
# s={11,22,33}
# s.discard(33)
# print(s)

#intersection,difference,symmetric_difference
# s={11,22,33}


# summery:
# s={11,22,33,44}
# it is unordered,mutable,heterogeneous,collection of immutable elements only DNA
#add ,remove,pop , discard,clear, intersection,difference,symmetric_difference

students={'om','raj''moh'}
students=set()

# un 
# mutable
# hclie
# dna

'''
#operation
1.add
2.remove() , pop() ,discard(), clear(), del var

'''
# test1={1,2,3,4,5,6,7,8,9}
# test2={11,22,33,44,55,66,77,88,99}
# test3={21,22,23,24,25,26,27,28,29}
# eligible=test1.intersection(test2)
# print(eligible)
# print(test1.difference(test2))  #{1, 2, 3, 4, 5, 6, 7, 8, 9}
# print(test2.difference(test1))  #{33, 66, 99, 11, 44, 77, 22, 55, 88}
# print(test1.symmetric_difference(test2))   #{33, 66, 99, 1, 2, 3, 4, 5, 6, 7, 11, 44, 77, 8, 9, 22, 55, 88}

#intersection_update
# s1={1,2,3,4,5,6,7,8,9}
# s2={4,5,6,7,8,11,22,33,44}
# print(s1.intersection_update(s2))  # {4, 5, 6, 7, 8}
# print(s2.intersection_update(s1))  # {4, 5, 6, 7, 8}
# print(s1)
# print(s2)

#symmetric_difference
# s1={1,2,3,4,5,6,7,8,9}
# s2={4,5,6,7,8,11,22,33,4}
# print(s1.symmetric_difference_update(s2))
# print(s1)          # {1, 2, 3, 9, 33, 11, 22}  

#issubset()
# s1={1,2,3,4,5,6,7,8,9}
# s2={3,4,5,6,11,22}
# print(s2.issubset(s1))    #False
# print(s1.issuperset(s2))  #False
# print(s2.issuperset(s1))  #False
# print(s2.isdisjoint(s1))  #False   



# isdisjoint()
# - Return Value:
# - True → not intersection
# - False → when common elements

# union() → returns a new set with all elements combined. 
# Original sets stay unchanged.

# update() → modifies the original set by adding elements from others.
# Returns None.

# #update
# s1={1,2,3,4,5,6,7,8,9}
# s2={3,4,5,6,11,22}
# print(s2.update(s1))
# print(s2)

# #union 
# s1={1,2,3,4,5,6,7,8,9}
# s2={3,4,5,6,11,22}
# print(s2.union(s1))


