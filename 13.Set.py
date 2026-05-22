'''
a set is a built-in data type used to store a collection of unique items.

Key Features of Sets
Unordered (items do not have a fixed position)
No duplicate values
Mutable (you can add/remove items)
Fast membership testing (in keyword)
Sets are unindexed 

'''

# Creating a Set

# Using curly braces
numbers = {1, 2, 3, 4}

# Using set() constructor
letters = set(["a", "b", "c"])

# Duplicate Values Are Removed
data = {1, 2, 2, 3, 3, 3}
print(data) # Output: {1, 2, 3}

# Common Set Operations

# Add an Item
fruits = {"apple", "banana"}
fruits.add("orange")

print(fruits)

#Remove an Item
fruits.remove("banana")

# If the item may not exist, use:

fruits.discard("banana")
print(fruits)



# Set Operations (Math Style)

#1. Union (combine sets)
A = {1, 2, 3}
B = {3, 4, 5}

print(A | B) #Output: {1, 2, 3, 4, 5}

#2. Intersection (common items)
print(A & B) # {3}

#3. Difference
print(A - B)  # Output: {1, 2}

'''

len(s): Returns the length of the set
s.clear(): empties the set s.
s.union({8,11}): Returns a new set with all items from both sets.
s.intersection({8,11}): Returns a set which contains only item in both sets {8}.

'''
