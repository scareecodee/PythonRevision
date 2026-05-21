'''

Important String Functions

1. len()

Returns number of characters.

s = "python"

print(len(s))

Output:6


2. lower()

Converts to lowercase.

s = "PYTHON"

print(s.lower())

Output: python


3. upper()

Converts to uppercase.

s = "python"

print(s.upper())

Output: PYTHON


4. capitalize()

First letter uppercase.

s = "python"

print(s.capitalize())

Output: Python

5. title()

Capitalizes each word.

s = "hello world"

print(s.title())

Output: Hello World

6. strip()

Removes spaces from both sides.

s = "   python   "

print(s.strip())

Output:python

6.1 lstrip()

Left side spaces removed.

print("   hi".lstrip())

6.2 rstrip()

Right side spaces removed.

print("hi   ".rstrip())

7. replace()

Replaces substring.

s = "I like Java"

print(s.replace("Java", "Python"))

Output: I like Python

8. find()

Returns index of first occurrence.

s = "python"

print(s.find("t"))

Output:

2

If not found:

print(s.find("z"))

Output:
-1

9. index()

Same as find() but gives error if not found.

s = "python"

print(s.index("t"))

Output:

2
print(s.index("z"))

Output:

ValueError

10. count()

Counts occurrences.

s = "banana"

print(s.count("a"))

Output:
3


11. startswith()

Checks prefix.

s = "python"

print(s.startswith("py"))

Output:

True
12. endswith()

Checks suffix.

print(s.endswith("on"))

Output:

True

13. split()

Converts string → list.

s = "a b c"

print(s.split())

Output:

['a', 'b', 'c']
Split Using Separator
s = "a,b,c"

print(s.split(","))

Output:

['a', 'b', 'c']
14. join()

Converts list → string.

lst = ['a', 'b', 'c']

print("-".join(lst))

Output:

a-b-c

15. isalpha()

Checks all alphabets.

print("abc".isalpha())

Output:

True

16. isdigit()

Checks digits only.

print("123".isdigit())

Output:

True

17. isalnum()

Checks alphabet or digits.

print("abc123".isalnum())

Output:

True

18. isspace()

Checks only spaces.

print("   ".isspace())

Output:

True


19. format()

String formatting.

name = "Sundram"
age = 21

print("My name is {} and age is {}".format(name, age))
Modern Formatting — f-string

Most important nowadays.

name = "Sundram"

print(f"Hello {name}")  // f string

Output:

Hello Sundram
Escape Sequence Characters
Escape	Meaning
\n	New line
\t	Tab
\\	Backslash
\"	Double quote

Example:

print("Hello\nWorld")

Output:

Hello
World

String Concatenation
a = "hello"
b = "world"

print(a + b)

Output:

helloworld


String Repetition
print("hi" * 3)

Output:
hihihihi


# Membership Operators
s = "python"

print("py" in s)
print("java" not in s)

Output:

True
True
Important Interview/Tricky Points
Strings are Immutable
s = "abc"

s.replace("a", "x")

print(s)

Output:

abc

Because replace() returns new string.

Correct:

s = s.replace("a", "x")
String Comparison
print("abc" == "abc")

Compares values.

a = "python"
b = "python"

print(a is b)

May return True due to string interning.

But:

== → compares values
is → compares memory identity

Use == for strings.

Summary Table
Function	Purpose
len()	length
lower()	lowercase
upper()	uppercase
strip()	remove spaces
replace()	replace text
find()	search substring
count()	count substring
split()	string → list
join()	list → string
startswith()	prefix check
endswith()	suffix check
isdigit()	digit check
isalpha()	alphabet check
isalnum()	alphanumeric check


'''