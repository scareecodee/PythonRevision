'''
Dictionary in Python

A dictionary is a built-in data type in Python used to store data in key-value pairs.

It is:

Mutable → can change after creation
Unordered (before Python 3.7)
Ordered (Python 3.7+ preserves insertion order)
Indexed using keys, not positions

'''

student = {
    "name": "Kakashi",
    "age": 25,
    "marks": 90
}

print(student)

# Accessing value
print(student["marks"]) # value corresponding to key "marks"

# in above method if key is not present then error will be show . Better to us get() function

print(student.get("marks")) 
print(student.get("phone")) # key "phone" not present . so output will be NONE



# key must be unique
student={
    "name":"sundram",
    "name":"kumar"
}

print(student) # Latest value replaces old one. so output will be { name : kumar }

'''
2. Keys must be immutable

Allowed:

int
float
string
tuple

Not allowed:

list
dictionary
set

'''


# Adding a element in dictionary


student={
    "name":"sundram kumar",
    "course":"btech",
    "id":"b524066",
    "age":19
}

print(student)

student["city"]="Motihari" # key "city" is not present in the student . so an element will be added with key "city" and value "Motihari"
print(student)

#Updating Elements
student["age"] = 30 # key "age" is present in student . so corresponding value will be updated

print(student)

# Deleting an element ---> use pop() method to delete an element . pop method returns the corresponding value.

x = student.pop("name")  # element corresponding to key "name" will be deleted

print(x)
print(student)

# keys() ---> this method returns all the keys of dictionary


student={
    "name":"sundram kumar",
    "course":"btech",
    "id":"b524066",
    "age":19
}

x=student.keys()
print(x)

# values() ---> this method returns all the values of dictionary


student={
    "name":"sundram kumar",
    "course":"btech",
    "id":"b524066",
    "age":19
}

x=student.values()
print(x)

# clear() ---> deletes all elements of dictionary


