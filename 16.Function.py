'''
Functions in Python

A function is a reusable block of code that performs a specific task.

Instead of writing same code again and again, we put it inside a function and call it whenever needed.


Creating a Function

Syntax

def function_name(parameters):
    statements


def → keyword to define function
function_name → function name
parameters → input values
indentation defines function body


'''

#fn without parameter
def add():
    num1=int(input("Enter the first number "))
    num2=int(input("Enter the second number "))
    print(num1+num2)

# fn with parameter
def add(a, b):
    print(a + b)

add(2, 3)
add(5, 7)


# Arguments vs Parameters
def add(a, b):   # a,b are parameters --> variables to store argument (value)
    print(a + b)

add(2, 3)        # 2,3 are arguments  ---> actual value that we pass when fn is called.

#With  Return ---> return sends value back from function. transfers control to calling place.

def add(a, b):
    return a + b

result = add(2, 3)

print(result)


def calc(a, b):
    return a+b, a-b  # return tuple (a+b, a-b)

x = calc(10, 5)

print(x) # (15,5) will be printed

#Default Parameters

def greet(name="Guest"):
    print("Hello", name)

greet()  # no argument is passed . so default value will be used . so Hello, Guest will be printed

greet("Naruto") # argument is passed . so default value will not be used , rather passed value will be used . so Hello, Naruto will be printed.


# Keyword Arguments
def student(name, age):
    print(name, age)

student(age=20, name="Kakashi") # Order doesn't matter when using parameter name.

# Lambda Functions --> Anonymous one-line functions.

'''
Syntax
lambda parameters : expression

'''

square = lambda x: x*x

print(square(5)) #Output:25


'''

Yes. In Python, functions are objects.

That means functions can:

be stored in variables
passed as arguments
returned from other functions
stored in data structures
created at runtime

This is because Python treats functions as first-class objects.

'''

def greet():
    print("Hello")

print(type(greet)) # <class 'function'>

def greet():
    print("Hello")

x = greet

x() # call the fn greet ---> prints Hello


'''
Memory Understanding
def greet():
    print("Hello")

Python creates:

a function object in memory
variable greet stores reference to it

Similar to:

x = 10

where x references integer object 10.

'''