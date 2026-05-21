'''
A string is a sequence of characters enclosed inside:

single quotes ' '
double quotes " "
triple quotes ''' ''' or """ """



Characters have indexes.

s = "python"
Character	p	y	t	h	o	n
Index	    0	1	2	3	4	5

Negative indexing:

Character	p	y	t	h	o	n
Index	   -6	-5	-4	-3	-2	-1


length of string= no of characters in string

'''


s = "python"


# Accessing Characters --> use corresponding index
print(s[0])
print(s[3])
print(s[-1])


# 2. Strings are Immutable ---> Strings cannot be changed after creation.

s = "python"

# s[0] = "j"  Output: TypeError --> because strings are immutable

print(len(s)) #Returns number of characters.


'''
String Slicing

Syntax:

string[start : end : step]
start included
end excluded

'''

print(s[0:4]) # prints pyth
print(s[:4]) # prints pyth
print(s[1:]) # prints ython
print(s[:]) # prints python
print(s[:6]) #  prints python