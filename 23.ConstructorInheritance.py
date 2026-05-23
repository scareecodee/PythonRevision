# If child class does not have its own constructor, then parent class constructor gets called automatically.

class Parent:

    def __init__(self):
        print("Parent constructor")

class Child(Parent):
    pass

c = Child()

'''

Output ---> Parent constructor
Why?

Because:

Child has no constructor
so Python uses parent's __init__() { parents constructor}
Internally
c = Child()

Python searches:

Does Child have __init__()?
No
Go to Parent
Call parent's constructor

'''


'''
But If Child Has Its Own Constructor

Then parent constructor is NOT called automatically.

'''

class Parent:

    def __init__(self):
        print("Parent constructor")

class Child(Parent):

    def __init__(self):
        print("Child constructor")

c = Child()

'''
Output
Child constructor

Only child constructor runs.

'''



