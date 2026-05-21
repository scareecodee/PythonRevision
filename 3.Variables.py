# A variable is the name given to a memory location in a program . variable is a container that holds values.

#Python is dynamically typed.
# You do NOT need to specify data type.

'''
creating variables . 
Syntax ---> variable_name = value

x = 10
name = "Kakashi"

Here:

x stores 10
name stores "Kakashi"

'''

_x = 10
name = "Kakashi"
print(_x,name)


'''
Identifiers in Python

Identifiers are the names given to variables, functions, classes, modules, objects, etc.

Rules --->

1.Can contain letters, digits, and underscore
2.Cannot start with a digit
3.Keywords Cannot Be Used
4.Case Sensitive
Python treats uppercase and lowercase differently.

'''

import keyword

print(keyword.kwlist)  # prints keywords in python . Not exact depends on python version.