'''
What is an Exception?

An exception is an error that occurs during program execution.

try and except

Basic syntax:

try:
    # risky code

except:
    # handling code



Flow of Execution

try block runs
If no error:
except skipped

If error occurs:
remaining try code stops
matching except executes

'''

try:
    num = int(input("Enter: "))
    print(10 / num)

except ZeroDivisionError:
    print("Cannot divide by zero")

except ValueError:
    print("Invalid input")




# Exception Object
try:
    print(10 / 0)

except Exception as e:
    print(e)


'''
Output
division by zero
e stores error object/message.

'''



'''

Common Exceptions
Exception	Meaning
ZeroDivisionError	divide by zero
ValueError	invalid value
TypeError	wrong type
IndexError	invalid index
KeyError	invalid dictionary key
NameError	variable not defined
FileNotFoundError	file missing

'''


'''
finally Block

finally always executes.

Whether exception occurs or not.

Syntax
try:
    risky code

except:
    handling code

finally:
    always runs

'''
try:
    print(10 / 0)

except:
    print("Handled")

finally:
    print("Finally block")


'''
Handled
Finally block
'''