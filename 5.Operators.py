'''

Operators are special symbols used to perform operations on values and variables.

| Operator Type | Examples          |
| ------------- | ----------------- |
| Arithmetic    | `+ - * / % // **` |
| Assignment    | `= += -= *=`      |
| Comparison    | `== != > < >= <=` |
| Logical       | `and or not`      |
| Bitwise       | `& \| ^ ~ << >>`  |
| Membership    | `in`, `not in`    |
| Identity      | `is`, `is not`    |

'''

a = 10
b = 5

print(a + b)  # 10+5=15 will be printed

'''
Here:

+ is operator
a and b are operands

'''

a=5
b=2
print(a/b) # 2.5 will be printed


# Floor Division --> Removes decimal part.

print(10 // 3) # Output: 3


'''
Modulus %
Returns remainder.

'''
print(10%3) 


'''
Exponent operator
2**3 = 2*2*2 
'''

print(2 ** 3)
print(4**0.5)  # square root of 4 will be printed

print(not True)


'''
is ---> it checks whether two variables point to the same object in memory.
== ---> compares value/content
'''

a = [1, 2]
b = a

print(a is b)  # a and b both points to same object
print(a==b) # true as content is same

a = [1, 2]
b = [1, 2]

print(a is b) # a and b points to two diff objects . so false will be printed