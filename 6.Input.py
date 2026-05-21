'''

input() Function in Python

The input() function is used to take input from the user during program execution.

SYNTAX--> input(prompt)

prompt → optional message shown to the user
Returns → user input as a string

'''

a=input("Enter the first number")
b=input("Enter the second number ")

print(type(a)) # prints <class 'str'>

print(a+b) # if input is 5 and 10 then a will store "5" (string) and b will store "10" (strig) and + will perform concatenation of "5" and "10" . so 510 will be printed.

print(int(a)+int(b)) # prints 15