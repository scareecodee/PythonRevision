'''
Rules for Method Overriding
1. Same method name
show()

must be same.

2. Usually same parameters

Possible to change parameters, but not recommended.

'''


class Animal:

    def sound(self):
        print("Some sound")


class Dog(Animal):

    def sound(self):
        print("Bark")


class Cat(Animal):

    def sound(self):
        print("Meow")


d = Dog()
c = Cat()

d.sound()
c.sound()