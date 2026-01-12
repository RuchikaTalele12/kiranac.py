# 29 Dec 25
# string(str)
# indexing
# slicing
#------------
#str : it is collection of charachers. '',"",
# institute ='The codecubes'
# print(type(institute))    #<class 'str'>

# x='3.4'
# print(type(x))

# rajesh

# right to left indexing  -negative /reverse indexing
# =0 ,-1 ,-2 ,-3 ,-4

# left to right indexing -positive / forward indexing
# =0 , 1, 1, 2 ,3 ,4

#-----------------------------------------
# - String = sequence of characters in quotes.
# - Quotes: ' ' , " " , ''' ''' (multi‑line in Python).
# - Immutable → cannot change directly.
# - Indexed → first character at position 0.
# - Operations:
# - Concatenate → "Hi" + "Bye" → "HiBye"
# - Repeat → "Hi"*3 → "HiHiHi"
# - Slice → "Apple"[1:3] → "pp"

# - Common methods:
# - .upper() → uppercase
# - .lower() → lowercase
# - .strip() → remove spaces
# - .replace() → replace text
# - .split() → break into list
# - .join() → join list into string

#-------------------------------------------
# how to access char.string
# indexing:if we want to access single char from string
# var[index]
# name[]

# ex :
# name="rajesh"
# print(name[-2])

# institute= 'the kiran academy'
# print(institute[-9])
# print(institute[1])
# # print(institute[5])
# print(institute[0]+institute[4]+institute[-7])
# print(f'{institute[0]},{institute[4]},{institute[-7]}')

#-------------------------------------------
# slicing:if we want to use multiple char from string

# variable[startindex : Endindex : stepvalue]
# startindex =>slicing will start from SI 
# Endindex =>slicing will start before EI 
# stepvalue => forward => +Value
#              reverse => -value 

# name="rajeshkumar"
# print(name[0:6:1])
# print(name[6:-1:1])
# print(name[-1:-6:-1])

# language = 'python programming language'
# print(language[0:6:1])
# print(language[7:-9:1])
# print(language[-1:-9:-1])
# print(language[-8:27:1])
# print(language[18:25:1])
# print(language[-22:-28:-1])

# variable[startIndex:EndIndex:StepValue]
#frorward => 0
#reverse =>-1
#StartInde=> starting of string
#EndIndex => last of string 
#stepvalue => +1 =its default, -1 , 2

# name="jayesh"
# print(name[0:3:1])

# institute='java by kiran'
# print(institute[:4])
# print(institute[-5:])
# print(institute[-6:-1])
# print(institute[3::-1])
# print(institute[::-1])

