'''
1. Class

A class is a blueprint/template for creating objects.

Syntax

class ClassName:
    pass

    
2. Object

Object is an instance of a class.

Example
class Car:
    pass

car1 = Car()
car2 = Car()

print(car1)
print(car2)


Everything inside this class becomes a member:

member variables
member functions


'''

class Student:

    numStudents=10  # class Attribute

    def __init__(self, name, age):
        self.name = name   #  instance attribute

        '''
        self refers to the current object. 
        self is not a keyword.
        But by convention, Python programmers always use self.

        '''
        
        self.age = age #instance attribute


s1 = Student("Sundram", 21)

print(s1.name)  # name is instance attribute so we need to access it using class object


print(s1.numStudents) # accessing class att. using object of class

print(Student.numStudents) # accessing class att. using  class name



''''

Instance attributes ---->  belong to individual objects.

Class Attributes --> Class attributes are shared by all objects (common memory space for all object). can be accessed using object of class or using class name.

'''