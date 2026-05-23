'''
Operator Overloading in Python

Operator overloading means:

Giving special meaning to operators for user-defined objects.

Example:

5 + 3

Here + works for integers.

But we can also make + work for our own classes.

Why Operator Overloading?

Suppose we have a class Point.

Instead of writing:

p3 = p1.add(p2)

we can write:

p3 = p1 + p2

This makes code cleaner and more readable.

Python Uses Special Methods

Python internally calls special methods (magic methods / dunder methods).

Example:

a + b

internally becomes:

a.__add__(b)
Common Operator Overloading Methods
Operator	Method
+	__add__()
-	__sub__()
*	__mul__()
/	__truediv__()
//	__floordiv__()
%	__mod__()
**	__pow__()
<	__lt__()
>	__gt__()
==	__eq__()
!=	__ne__()
<=	__le__()
>=	__ge__()

'''

# Overloading +

class Point:

    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __add__(self, other):
        return Point(self.x + other.x,
                     self.y + other.y)

    def __str__(self):
        return f"({self.x}, {self.y})"


p1 = Point(2, 3)
p2 = Point(4, 5)

p3 = p1 + p2 # call the function __add__  ----> So, slef=p1 and other=p2 . so self.x==p1.x=2 , self.y=p1.y=3 and other.x=p2.x=4 , other.y=p2.y=5

print(p3)

'''
Output
(6, 8)
What Happened Internally?
p1 + p2

becomes:

p1.__add__(p2)

'''
