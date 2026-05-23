'''
Class Method in Python

A class method is a method that works with the class itself, not individual objects.

It uses:

@classmethod decorator
cls parameter

Why Use Class Methods?

Class methods are mainly used for:

Accessing class variables
Modifying class variables

'''


class Student:

    school = "ABC School"

    @classmethod
    def show_school(cls):
        print(cls.school)  # cls.school ==> Student.school = "ABC School"

Student.show_school()  # python internally does Student.show_school(Student)



class Student:

    school = "ABC"

    @classmethod
    def change_school(cls, new_name):
        cls.school = new_name

Student.change_school("XYZ")

print(Student.school)



'''

cls is Not a Keyword

Like self, cls is only a convention.

You could write:

@classmethod
def show(anything):
    pass

But Python programmers use cls.

'''



'''
Static Method in Python

A static method is a method that:

belongs to the class
but does NOT use:
self (object)
cls (class)

It behaves like a normal function placed inside a class.

'''

class Math:

    @staticmethod
    def add(a, b):
        return a + b

print(Math.add(2, 3))  # static method can be called using class name or using object of class



class Demo:

    x = 100

    def instance_method(self):
        print(self.x)

    @classmethod
    def class_method(cls):
        print(cls.x)

    @staticmethod
    def static_method():
        print("No self or cls")

d = Demo()

d.instance_method()
Demo.class_method()
Demo.static_method()