'''
1. Opening a File

Python uses the open() function.

Syntax
file = open("filename", "mode")


Common  File Modes
Mode	Meaning
------------------------------------------
"r"	    Read file
"w"	    Write file (overwrites existing content)
"a"	    Append to file
"x"	    Create new file
"b"	    Binary mode
"t"	    Text mode (default)
"r+"	Read and write

'''


file=open("/home/sundramkumar/PythonRevision/15.Loop.py","r")
content=file.read()
print(content)
file.close() #----> closes the file

'''
Writing to a File
Example
file = open("sample.txt", "w")
file.write("Python is awesome")
file.close()

⚠ "w" mode erases previous content.

'''

# Appending Data
file = open("sample.txt", "a")
file.write("\nNew line added")
file.close()

# Using with Statement (Best Practice) --> The with statement automatically closes the file when any error occurs or job is completed.

with open("sample.txt", "r") as file:
    content = file.read()
    print(content)

#Checking if File Exists
import os

if os.path.exists("sample.txt"):
    print("File exists")
else:
    print("File not found")


# Deleting a File
import os
os.remove("sample.txt")




'''

| Operation        | Function      |
| ---------------- | ------------- |
| Open file        | `open()`      |
| Read file        | `read()`      |
| Read line        | `readline()`  |
| Read all lines   | `readlines()` |
| Write file       | `write()`     |
| Close file       | `close()`     |
| Move cursor      | `seek()`      |
| Current position | `tell()`      |


'''