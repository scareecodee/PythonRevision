'''
Inheritance in Python

Inheritance is an OOP feature where one class acquires properties and methods of another class.

It allows:

code reuse
extending existing classes
hierarchical relationships


Basic Syntax
class Parent:
    pass

class Child(Parent):
    pass

Here:

Parent → base/super/parent class
Child → derived/sub/child class

'''

class Parent:

    def show(self):
        print("Parent method")

class Child(Parent):
    pass

c = Child()

c.show()



# Types of Inheritance in Python

# 1. Single Inheritance  ---> One parent → one child


class A:
    pass

class B(A):
    pass


# 2. Multilevel Inheritance --> Chain inheritance.

class Grandparent:

    def house(self):
        print("Grandparent house")

class Parent(Grandparent):
    pass

class Child(Parent):
    pass

c = Child()

c.house()

# 3. Multiple Inheritance --> Child inherits from multiple parents.

class Father:

    def skills(self):
        print("Driving")

class Mother:

    def talent(self):
        print("Cooking")

class Child(Father, Mother):
    pass

c = Child()

c.skills()
c.talent()



