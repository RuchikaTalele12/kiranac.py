# # 9-jan-26
# todays agenda
# dict
# methods

# dict
#it is comma sep key and value pair within {}
# syntax : {k1:v1 ,k2:v2 ,....}

# details={'name':'raj','age':34,'percentage':89}
# print(type(details))         # <class 'dict'>

# key:
# immutable only (int,float,bool)
# unique

# values:
# # both
# details={'name':'ruc','age':21,'per':89.90,'lang':['python','java'],'marks':{'python':43,'java':98},'roll':65}
# print(details)  #{'name': 'ruc', 'age': 21, 'per': 89.9, 'lang': ['python', 'java'], 'marks': {'python': 43, 'java': 98}, 'roll': 65}

'''
ex: 

square={1:1,2:4,3:9}

marks={'kk':45,'ss':98,'dd':33}

chapter1={1.1:'introduction',2:'class and object', 3:'attributes and methods'}

att={1:89,2:78,3:98,2:90}
print(att)        #{1: 89, 2: 90, 3: 98}

'''
# india_states = {
#     "Maharashtra": {
#         "Capital": "Mumbai",
#         "Districts": ["Jalgaon", "Pune", "Nagpur", "Nashik", "Aurangabad", "Thane"]
#     },
#     "Gujarat": {
#         "Capital": "Gandhinagar",
#         "Districts": ["Ahmedabad", "Surat", "Rajkot", "Vadodara", "Bhavnagar"]
#     },
#     "Madhya Pradesh": {
#         "Capital": "Bhopal",
#         "Districts": ["Indore", "Jabalpur", "Gwalior", "Ujjain", "Sagar"]
#     },
# }
# print(india_states)
# Example usage:
# for state, info in india_states.items():
#     print(f"{state} → Capital: {info['Capital']}, Districts: {', '.join(info['Districts'])}")

#-----

# jalgaon_district = {
#     "Jalgaon Taluka": ["Mehrun", "Khedi", "Mamurabad", "Tarsod"],
#     "Yawal Taluka": ["Savda", "Khadgaon", "Amalgaon", "Khadki"],
#     "Raver Taluka": ["Waghoda", "Nimbhora", "Chandur", "Waghode"],
#     "Bhusawal Taluka": ["Bhusawal", "Hatgaon", "Khadki", "Varangaon"],
# }
# print(jalgaon_district)

#-----

# programming_languages = {
#     "Python": "Guido van Rossum",
#     "Java": "James Gosling (Sun Microsystems)",
#     "C": "Dennis Ritchie (Bell Labs)",
#     "C++": "Bjarne Stroustrup",
#     "JavaScript": "Brendan Eich (Netscape)", 
# }
# print(programming_languages)

#-----
# personal_info={
#     'name':'ruc tae','age':21}

#---
# s1={1: {'name':'ru','age':6},2:{'name':'mu','age':7}}

# --

# Batch of students
# batch = {12 : {1:{'name':'om','age':21},2:{'name':'ram','age':21}},12:{1:{'name':'kom','age':21}}}

#----------
# Employee={'em_name':'om','salary':21000}

# -----
# employee_no={12:{'name':'om','salary':21,'dep':'python'},21:{'name':'omi','salary':2100,'dep':'java'}}
# print(employee_no)

#-----
# jbk101={'name':'raj','salary':223333}
#---
