'''
Tuples in Python

A tuple is a collection data type used to store multiple values.

Tuples are:

Ordered
Immutable
Allow duplicates
Can store different data types

'''

t = (10, "python", 3.14, True)

print(t) # Output: (10, 'python', 3.14, True)

t=()
print(t)

#Single element tuple
t1=(5,) # tuple with only one element needs a comma

t2=(5) # is just an integer not a tuple.

print(type(t1))  # <class tuple>
print(type(t2))  # <class int>


# Indexing
t = (10, 20, 30)

'''

Value	10	20	30
Index	0	1	2

Negative indexing:

Value	10	20	30
Index	-3	-2	-1

'''

# Accessing Elements
t = (10, 20, 30)

print(t[0]) # 10 will printed
print(t[-1]) # 30 will be printed


# Tuples are Immutable --> This is the MOST important property.

t = (1, 2, 3)

# t[0] = 100 Output: TypeError --> Because tuples cannot be modified.





