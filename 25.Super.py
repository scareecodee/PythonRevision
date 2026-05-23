'''
super() follows MRO order.
super() does NOT simply call parent class.

It calls the next class in MRO.

This is one of the most misunderstood things in Python inheritance.

'''



class A:
    def show(self):
        print("A")

class B(A):
    def show(self):
        print("B")
        super().show()

class C(A):
    def show(self):
        print("C")
        super().show()

class D(B, C):
    def show(self):
        print("D")
        super().show()

obj = D()
obj.show()

'''
Output
D
B
C
A
Why This Output?

MRO of D:

[D, B, C, A, object]

Flow:

D.show()
   ↓ super()
B.show()
   ↓ super()
C.show()
   ↓ super()
A.show()

'''