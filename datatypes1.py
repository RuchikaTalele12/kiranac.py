# Data-types = tell us what kind of value a variable holds.and what operation can be perform it 
               

# 👉 Fundamental types = basic building blocks 
# = (numbers, text, truth values).

# 👉 Collective types
#  = collections that can hold multiple values together.

# 📌 Python Data Types
# Fundamental Types
# - int → whole numbers like 10, -5
# -it is used to store whole no
# age=34
# student_count=345
# print(type(age))       #<class 'int'>

# - float → decimal numbers like 3.14, -0.5
# -it is used to store decimal no
# percentage = 90.90
# print(type(percentage))     #<class 'float'>

# - complex → numbers with real and imaginary parts like 2 + 3j
# num=a+bj           ,a=real part , bj=imaginary part
# print (type(num))         #<class 'complex'>

#if i want to see real no only
#num=10+bj
#print (type(num)) 
#print (type.num)      #10


# - str → text like "Hello"

# - bool → truth values True or False

#------------------------------------------------

# Collective Types
# - list → ordered, changeable collection like [1, 2, 3]
# - tuple → ordered, unchangeable collection like (1, 2, 3)
# - set → unordered collection of unique items like {1, 2, 3}
# - frozenset → immutable version of a set like frozenset({1, 2, 3})
# - dict → key-value pairs like {"name": "Ruchika", "age": 21}
# - range → sequence of numbers like range(5) → 0,1,2,3,4


# balace=99
# print(type(balance)) 

# height=7.7
# print(type(height))
 
# c=4+6j
# print(type(c))
# print(c.real)
# num=c.real
# print(num**2)
# print(c.imag)

#-------------------------------------------

# real part of complex no can be int or float
# imaginary part of complex no must be decimal or float

#------------------------------------------
# integer -
# =binary
# =octal
# =decimal
# =hexa-decimal

# Binary=0 and 1
# var=0bvalue -method for written binary

# num=ob1010
# print(num)

# num=20
# print(bin(num))  #0b10100 
# #return the binary representation of an integer

# value => 0-7
# var = 0ovalue -method for written octal

#num=10
#print(oct(num)) #0o12 
# return the octal representation of an integer

# num=12
# print(oct(num))

# # Hexadecimal literal
# num = 0xface
# print(num)        # Output: 64206 (decimal)

# # Convert decimal to hexadecimal
# n = 123
# print(hex(n))     # Output: '0x7b'

# # Convert hexadecimal back to decimal
# print(int("0x7b", 16))   # Output: 123

#hexa-decimal
#value=>0-9 or a-f
#var=0xvalue

# num=0xvalueface
# print(num)
 
# n=123
# print(hex(n))