'''
Lists in Python

A list is a collection data type used to store multiple values in a single variable.

Lists are:

Ordered
Mutable ---> can be modified
Dynamic ---> size can change 
Allow duplicate values
Can store different data types

'''

lst = [] # Empty List

data = [10, "python", 3.14, True] # can store data of diff data types

print(data) # prints [10, "python", 3.14 , True]

print(type(data))  # A list is an object of class list. so output will be <class 'list'>



# Indexing

lst = [10, 20, 30, 40]

print(lst[0]) # print 10
print(lst[-2]) # print 30

'''
Value	10	20	30	40
Index	0	1	2	3

Negative indexing:

Value	10	20	30	40
Index	-4	-3	-2	-1

'''


# Lists are Mutable
# Unlike strings, lists can be changed.

lst = [1, 2, 3]

print(lst) # prints [1,2,3]
lst[0] = 100
print(lst) # prints [100,2,3 ]


# Important List Functions
# 1. append() ---> Adds element at end.

lst = [1, 2]

lst.append(3) # adds 3 to the end of lst

print(lst)  # Output:[1, 2, 3]


# 2. extend() ---> Adds multiple elements at end.

lst = [1, 2]

lst.extend([3, 4])

print(lst)  # Output:[1, 2, 3, 4]

# 3. insert(index, value)  --> Insert at specific index.

lst = [1, 3]

lst.insert(1, 2) # insert 2 at index 1

print(lst) # Output: [1, 2, 3]


# 8. count() --> Counts occurrences.

lst = [1, 1, 2, 3]

print(lst.count(1)) # count occurences of 1 in lst

Output: 2

# 9. sort() --> Sorts original list.

lst = [4, 1, 3, 2]

lst.sort()

print(lst) # Output: [1, 2, 3, 4]


# Descending Sort
lst.sort(reverse=True)


#10. reverse() --> Reverses original list.

lst = [1, 2, 3] 

lst.reverse()

print(lst) # Output: [3, 2, 1]

# length = no of elemnts in list . Can be find out using method --> len(list)
print(len([1, 2, 3])) # Output:3

# finding max element of a list ---> max(list)
print(max([1, 5, 2])) # Output: 5

#finding min element of a list --> min(list)
print(min([1, 5, 2])) # Output = 1


# finding sum of elements of a list ---> sum(list)
print(sum([1, 2, 3])) # prints 1+2+3=6


# Membership Operators  --> 1. in  2. not in
lst = [1, 2, 3]

print(2 in lst) # checks whether 2 is present in list or not ---> True
print(5 not in lst) # checks whether 5 is present in list or not --> True

#List Concatenation
a = [1, 2]
b = [3, 4]

print(a + b) # Output: [1, 2, 3, 4]

#List Repetition
print([1, 2] * 3) # Output: [1, 2, 1, 2, 1, 2]




# Nested Lists
matrix = [
    [1, 2],
    [3, 4]
]

print(matrix[1][0]) # Output: 3



'''

List Comprehension

Very important Python feature.

Syntax: [expression for item in iterable]

Example
squares = [x*x for x in range(5)]

print(squares)

Output:

[0, 1, 4, 9, 16]
With Condition
even = [x for x in range(10) if x % 2 == 0]

print(even)

Output:

[0, 2, 4, 6, 8]
Shallow Copy Issue (Important)
a = [1, 2, 3]
b = a

b[0] = 100

print(a)

Output:

[100, 2, 3]

Why?

Because both point to same list object.

Correct Copy
b = a.copy()

or

b = a[:]

'''


a = [1, 2, 3] 
b = a #a and b point to SAME list object in memory.


#So:

b[0] = 100 

# also changes a.

print(a) # [100,2,3] will be printed



# Shallow Copy
#Now:

a = [1, 2, 3]
b = a.copy()

# OR

b = a[:]

# Now Python creates a NEW list object.
b[0]=200
print(a) # [1,2,3] will be printed
print(b) # [200,2,3] will be printed


'''

Deleting Elements from List in Python

There are multiple ways to delete elements from a list.

Main methods:

remove()
pop()


Each works differently.

'''

# 1. remove() --> Removes element by VALUE (only first occurence of value is removed). if no occurence then error will be shown.
# SYNTAX --> list.remove(value)

lst = [20,10,20, 30]
lst.remove(20)

print(lst) # Output: [10,20, 30]

# 2. pop() ---> Removes using INDEX . Also returns removed element.
# Syntax --> list.pop(index) . if no index is passed it will remove the last element.

lst = [10, 20, 30]

x = lst.pop()

print(x) # 30
print(lst) # [10, 20]

# Remove Specific Index
lst = [10, 20, 30]

lst.pop(1)

print(lst) # Output: [10, 30]


# clear() --> Removes all elements. List still exists.

lst.clear()
print(lst)

#List Slicing
lst=[10,20,30]
print(lst[0:2]) # [10,20] 