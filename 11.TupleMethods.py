# 1. count() ---> Counts how many times an element appears. if element not found output is zero.

t = (1, 2, 2, 3, 2)
print(t.count(2)) # Output: 3 ---> Because 2 appears 3 times.

# 2. index() ---> Returns index of first occurrence. if element not found error will be shown.

t = (1, 2, 2, 3)
print(t.index(2)) # Output:1


'''
Using Start and End in index()

Syntax:

tuple.index(value, start, end)
Example
t = (1, 2, 3, 2)

print(t.index(2, 2))

Output:

3

Search starts from index 2.

'''

# 3. len() ---> Returns number of elements.


t = (1, 2, 3)

print(len(t)) # Output: 3


# 4. max() ---> returns Largest element.

t = (1, 5, 2)

print(max(t)) # Output:5


# 5. min() --> returns Smallest element.

t = (1, 5, 2)

print(min(t))

Output: 1


# 6. sum() --> Adds numeric elements.

t = (1, 2, 3)

print(sum(t)) # --> Output: 6


# 7. sorted() ---> Returns sorted LIST.

'''

Important:

does NOT return tuple
returns list
Example
t = (4, 1, 3, 2)

print(sorted(t))

Output:

[1, 2, 3, 4]

Type:

print(type(sorted(t)))

Output:

<class 'list'>

'''


'''

Other Useful Operations
Membership Operator
t = (1, 2, 3)

print(2 in t)

Output:

True
Concatenation
t1 = (1, 2)
t2 = (3, 4)

print(t1 + t2)

Output:

(1, 2, 3, 4)
Repetition
print((1, 2) * 3)

Output:

(1, 2, 1, 2, 1, 2)
Iterating Tuple
t = (10, 20, 30)

for x in t:
    print(x)
Nested Tuple Access
t = ((1, 2), (3, 4))

print(t[1][0])

Output:

3
Why Tuples Have Few Methods?

Because tuples are immutable.

So methods like:

append()
remove()
insert()
sort()

do NOT exist.

Important Interview Question
Does tuple have append method?
t = (1, 2)

t.append(3)

Output:

AttributeError

Because tuples cannot change.

'''


'''

Summary Table
Method/Function	Purpose
count(x)	count occurrences
index(x)	find position
len(t)	number of elements
max(t)	largest element
min(t)	smallest element
sum(t)	sum of elements
sorted(t)	returns sorted list

'''
