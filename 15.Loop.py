'''
Loops in Python are used to repeat a block of code multiple times.

Python mainly has:

for loop
while loop
Why Loops?

Without loops:

print("Hello")
print("Hello")
print("Hello")

Using loop:

for i in range(3):
    print("Hello")

'''

# 1. for Loop --> Used when we know how many times to iterate.

'''
Syntax
for variable in iterable:
    statements

iterable can be:

list
tuple
string
set
dictionary
range()

'''

# Loop Through List
fruits = ["apple", "banana", "mango"]

for fruit in fruits:
    print(fruit)

'''

Output:
apple
banana
mango

'''

# Loop Through String
for ch in "Python":
    print(ch)


'''
Output:

P
y
t
h
o
n

'''

# range() Function

for i in range(5):   # Starts from 0 by default . loop wil run for 0,1,2,3,4 (5 is excluded)
    print(i)


'''
Output:

0
1
2
3
4

'''

range(start, stop)
for i in range(2, 6):  # 6 will be excluded
    print(i)

'''
Output:

2
3
4
5

'''

# range(start, stop, step)

'''

for i in range(1, 10, 2):
    print(i)

Output:

1
3
5
7
9

'''

# Reverse Loop
for i in range(5, 0, -1):
    print(i)

'''
Output:

5
4
3
2
1

'''


# 2. while Loop --> Runs until condition becomes false.

'''
Syntax
while condition:
    statements

'''
i = 1

while i <= 5:
    print(i)
    i += 1

'''
Output:
1
2
3
4
5

'''


# Infinite Loop  --> Runs forever unless stopped.
# while True:
#     print("Hello")


# Loop Control Statements

# 1. break  --> Stops loop immediately. transfers the control to outside the loop block.

for i in range(10):
    if i == 5:
        break
    print(i)

'''
Output:

0
1
2
3
4

'''

# 2. continue -->‘continue’ is used to stop the current iteration of the loop and continue with the next one.

for i in range(5):
    if i == 2:
        continue
    print(i)

'''
Output:

0
1
3
4

'''

# 3. pass --> Does nothing. Used as placeholder.

for i in range(5):
    pass


# else with Loops . else runs when loop finishes normally.
 
for i in range(5):
    print(i)
else:
    print("Loop finished")

'''
Output:
0
1
2
3
4
Loop finished

'''
