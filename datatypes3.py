
# Method:

#function:

# variable.method()

# # upper()
# name="vaibhav patil"
# print(name.upper())

# #lower 
# name="VAIBHAV PATIL"
# print(name.lower())

# # title()
# institute ="the kiran accademy"
# print(institute.title())

# # Captitalize()
# name="ruchika"
# print(name.capitalize())

# course="data science"   #object  #immutable
# c=course.upper()
# print(course)    #data science
# print(c)
# print(id(course))
# print(id(c))

# #isalpha()
# name ="rajesh"
# print(name.isalpha())

# a='ruch1234'
# print(a.isalpha())

# d="Rucha Talele"
# print(d.isalpha())

## isnumeric
# d="1234"
# print(d.isnumeric())  #true  

# d="rk1234"
# print(d.isnumeric())  #false

# isupper()

# islower()

# istitle()

# # replace()
# cls='the keeran accademy'
# print(cls.replace('ee','i'))

# #index()
# name='sruchikas'
# print(name.index('i'))
# print(name.index('a'))
# print(name.index('r'))
# print(name.index('s',2))

# clas='the keeran academy'
# print(clas.index('e'))
# print(clas.index('e',10))

# x="python is a programming language python is a simple python is dyanamic"
# print(x.replace('python','Python'))


# x="python is a programming language python is a simple python is dyanamic"
# print(x.replace('python','Python',2))


# #count()   -it will count no of occurrences of substring in string
# cls='the keeran accademy'
# print(cls.count('a'))


# # split() -it will convert string into list
# institute='the kiran academy'
# print(institute.split())   #output:['the', 'kiran', 'academy']

# data='python,is,a,programming,language'
# print(data.split(','))     #output:['python', 'is', 'a', 'programming', 'language']

#institute='the-kiran-academy'
#print(institute.split('a'))   #output:['the-kir', 'n-', 'c', 'demy']

#strip()  -it will remove unwanted spaces from string
# name='rucha-talele'
# print(name.strip()) #output: 'rucha-talele'

# name='the kiran academy'
# print(name.strip('e')) #output: 'th kiran acadmy'


# lstrip()  -it will remove unwanted spaces from  left side of string
# name='   ruchika  '
# print(name.lstrip()) #output: 'ruchika  '

# rstrip()  -it will remove unwanted spaces from right side of string
# name='   ruchika  '
# print(name.rstrip()) #output: '   ruchika'

#startswith()  -it will check string is starting with given 
# substring or not
# name='ruchika talele'
# print(name.strartswith('ru')) #output: True
# print(name.startswith('ta')) #output: False
# print(name.startswith('Ru')) #output: False
# print(name.startswith('ruchika')) #output: True
# print(name.startswith('t,4,ele')) #output: False

# endswith()  -it will check string is ending with given
# substring or not
# name='ruchika talele'
# print(name.endswith('le')) #output: True
# print(name.endswith('ka')) #output: False
# print(name.endswith('Le')) #output: False
# print(name.endswith('talele')) #output: True

# institute='the kiran academy'
# print(institute.endswith('i'))   #false
# print(institute.endswith('y'))   #true
# print(institute.endswith('y',0,10))   #false
# print(institute.endswith('y',0,20))   #true

# # join()  -it will convert list into string
# words=['python','is','a','programming','language']
# print(' '.join(words))

# chars=['p','y','t','h','o','n'] --it is list
# print('-'.join(chars))
# print(''.join(chars))

#center()  -it will add spaces to both side of string
# name='ruchika'
# print(name.center(20))  #output: '      ruchika      '
# print(name.center(20,'*'))  #output: '******ruchika*******'
# print(name.center(30,'-'))  #output: '-----------ruchika-----------'
# print(name.center(25,'#'))  #output: '##########ruchika###########'

#-----
#revision 
#institute='the kiran academy'
#print(institute.isalpha())  #false
#print(institute.islower())  #true


# student = ['Alok', 'Bina', 'Chetan', 'Divya', 'Esha']
# for name in student :
#     if name.startswith('D') or name.startswith('E'):
#     print(name)     

# x=[raj,bina,chetan,divya,esha]
# for name in x:
#     if n.isnumeric():
#         print(name)

# student = ['Alok', 'Bina', 'Chetan', 'Divya', 'Esha123']
# for name in student :
#     if name.isalpha():
#         print(name)

# student = ['Alok', 'Bina', 'Chetan', 'Divya', 'Esha123']
# for name in student :
#     print(name.title())

# data=['neha','prerana','rehan']


# ______________________________________

# 2 jan 26
# todays agenda:
# string methods recap
# functions
# list data-type
#  # data-types recap
# int -it is used to store whole no
# float -it is used to store decimal no
# complex  -num=a+bj
#           a=real part , bj=imaginary part 
# str -it is collection of charachers. '',"",
# bool - truth values True or False
# list - it is collection of items/elements . it is ordered ,
#        changeable , allows duplicate members
# tuple - it is collection of items/elements . it is ordered ,
#         unchangeable , allows duplicate members       
# set   - it is collection of items/elements . it is unordered ,
# frozenset - it is collection of items/elements . it is unordered ,
#              unchangeable , no duplicate members
# dict      - it is collection of key-value pairs . it is ordered ,
#              changeable , no duplicate members
# range     - it is sequence of numbers . it is ordered ,
#              changeable , allows duplicate members
# char - not in python --it is used to store single char etc
# var-variable to store single char etc
# ex :var='char'

#-------------------------------------------
# methods -it is function associated with object
# function - it is block of code which performs specific task
# def - keyword to define function
# mname - method name / function name
# p1,p2 - parameters / arguments

# def mname()->returntype:
#     #statements
#     return value         -no parameters

# def mname(->)None:
#     #statements
#     return                #no return

# def mname(p1:datatype)->returntype:
#     #statements
#     return value        -single parameter

# def mname(p1:datatype, p2:datatype)->returntype:
#     #statements
#     return value      -multiple parameters

# # def mname(p1:datatype, p2:datatype)->returntype:
# #     #statements
# #     return value      -parameters
# # var.method()
#-------------------------------------------










