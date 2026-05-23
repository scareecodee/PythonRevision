'''
Constructor in Python (__init__)

A constructor is a special method that is automatically called when an object is created.

In Python, constructor is written using:

__init__()


| Concept               | Meaning                       |
| --------------------- | ----------------------------- |
| Constructor           | Special initialization method |
| Name                  | `__init__`                    |
| Automatically called? | Yes                           |
| First parameter       | `self`                        |
| Main purpose          | Initialize object data        |
| Can return value?     | No                            |
| Runs when             | Object creation happens       |


If you do not create a constructor explicitly, Python automatically provides a default constructor.

'''


class Student:

    def __init__(self):
        print("Constructor called")

Student()  # prints   "Constructor Called" as constructor is called automatically when object of class is created.

# Constructor Initializing Data

class Student:

    def __init__(self, name, age):
        self.name = name
        self.age = age

s1 = Student("Ram", 20)

print(s1.name)
print(s1.age)


# Types of Constructors

# 1. Default Constructor --> Constructor without parameters (except self).

class Demo:

    def __init__(self):
        print("Default constructor")

d = Demo()

# 2. Parameterized Constructor ---> Constructor with parameters.

class Student:

    def __init__(self, name):
        self.name = name

s1 = Student("Sundram")


#Constructor with Default Values
class Student:

    def __init__(self, name, age=18):
        self.name = name
        self.age = age

s1 = Student("Ram")

print(s1.age)