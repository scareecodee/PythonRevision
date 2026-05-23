'''
MRO (Method Resolution Order) in Python

MRO defines the order in which Python searches for methods and attributes in inheritance, especially in multiple inheritance.

obj.method()

Python checks classes in a specific order to find method().

Why MRO is Needed

Suppose multiple parent classes contain the same method.

Which one should Python call?

MRO solves this confusion. 

'''

class A:
    def show(self):
        print("A")

class B:
    def show(self):
        print("B")

class C(A, B):
    pass


obj = C()
print(C.mro()) # prints MRO of class C
obj.show() # "A" will be printed as MRO of class C is C->A->B->Object . Class A comes first.



'''

object Class

Every class in Python indirectly inherits from:

object

So MRO always ends with:

object

'''