'''
Conditional statements in Python are used to make decisions in a program.

They allow code to execute only when a condition is True.

Types of Conditional Statements
if
if-else
if-elif-else
Nested if

'''

# 1. if Statement ---> Executes code only if condition is true.

'''
Syntax
if condition:
    statement
'''
age = 18

if age >= 18:
    print("You can vote")

# Output: You can vote


# Indentation in Python ---> Python uses indentation (spaces/tabs) to define blocks.

if True:
    print("Inside if")
    print("Still inside if")

print("Outside if")


# 2. if-else Statement --> Runs one block if condition is true otherwise else block is executed.

'''
Syntax
if condition:
    statement1
else:
    statement2
'''

num = 5

if num % 2 == 0:
    print("Even")
else:
    print("Odd")

# Output: Odd


# 3. if-elif-else  --> Used for multiple conditions.

'''
Syntax
if condition1:
    statement1
elif condition2:
    statement2
else:
    statement3
'''

marks = 75

if marks >= 90:
    print("Grade A")
elif marks >= 70:
    print("Grade B")
elif marks >= 50:
    print("Grade C")
else:
    print("Fail")

# Output: Grade B


# Ternary Operator

age = 20

result = "Adult" if age >= 18 else "Minor"

print(result)