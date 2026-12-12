# Python Notes - My Learning Journey
# Started: 08 September 2026

# ====================================
# TABLE OF CONTENTS
# ====================================
# DAY 1 - Variables, Strings & Booleans
# DAY 2 - Arithmetic, Augmented Assignment, Modulus & Comparison Operators
# DAY 3 - Logical Operators & De Morgan's Laws
# DAY 4 - If / Elif / Else & Nested If Statements
# DAY 5 - Input, Type Conversion & String vs. Numeric Addition
# DAY 6 - While Loops & For Loops
# DAY 7 - Break & Continue
# DAY 8 - range()
# DAY 9 - Nested Loops
# DAY 10 - Functions
# DAY 11 - Return Statement & print() vs. return
# DAY 12 - Default Parameters
# DAY 13 - List Basics
# DAY 14 - Accessing, Modifying, Looping Through & Measuring Lists
# DAY 15 - List Methods, Copies & Aliases
# DAY 16 - Tuples
# DAY 17 - enumerate(), String Methods & Iterating Through Strings
# DAY 18 - join() & List Slicing
# DAY 19 - List Operators & Slicing with Steps
# DAY 20 - Membership Operators & List Operations Review
# DAY 21 - F-Strings & Formatting
# DAY 22 - Dictionaries & Nested Dictionaries
# DAY 23 - Constants & Multiple Assignment
# DAY 24 - Sets, List Comprehensions & Dictionary Review
# DAY 25 - Placeholders, round() & list()
# DAY 26 - Ternary Operators & Practice Challenge
# DAY 27 - Indentation Errors
# DAY 28 - Sets & pop() Behavior
# DAY 29 - Set Mathematical Operations, Removal Methods & Membership
# DAY 30 - Subsets & Supersets
# DAY 31 - Guard Clauses
# DAY 36 - Recursion, Lambda Sorting & Conditional Lambdas
# DAY 38 - Exception Handling
# DAY 39 - filter(), map() & Multiple Exception Blocks
# DAY 40 - OOP Foundations: Classes, Objects, Attributes & Modules
# DAY 41 - Constructors (__init__), Methods & Stateful Objects
# DAY 42 - Classmethods, Staticmethods, Decorators & @property
# DAY 43 - Encapsulation, Underscore Conventions (_ vs. __), Getters/Setters & Name Mangling
# DAY 44 - Inheritance (`class Child(Parent):`) & `super()`
# DAY 45 - Method Overriding, `super()` & Multiple Inheritance (`__mro__`)
# DAY 46 - Polymorphism (Method Overriding & Common Interfaces)
# DAY 47 - Duck Typing & Abstract Base Classes (`ABC` & `@abstractmethod`)
# DAY 48 - Information Hiding, Access Control (`_protected`, `__private`) & Name Mangling
# DAY 49 - Magic / Dunder Methods (`__init__`, `__str__`, `__len__`)
# DAY 50 - Operator Overloading & Container Magic Methods (`CustomList`)
# DAY 51 - Inheritance vs. Composition & Mixins
# DAY 52 - Method Types (`instance`, `@staticmethod`, `@classmethod`) & Factory Methods# DAY 52 - Method Types (`instance`, `@staticmethod`, `@classmethod`) & Factory Methods
# DAY 53 - Context Managers (`with`, `__enter__` & `__exit__`)
# DAY 54 - `*args`, `**kwargs` & Unpacking
# DAY 55 - Design Patterns, Singleton (`__new__`) & Factory Pattern
# DAY 56 - Behavioral Patterns: Observer & Strategy
# DAY 57 - Design Patterns: Command, Adapter, Decorator & Template Method
# DAY 58 - Design Patterns (Decorator, Template Method, State, Composite) & OOP Practice

# ====================================
# 📅 DAY 1 - 08 September 2026
# ====================================

# --- 1. VARIABLES ---
# A variable is a container that stores data.
# Python automatically detects the data type.

age = 20
score = 2100

# Tip:
# Variable names cannot contain spaces.
# Use snake_case instead.
# Example:
# my score = 100   ❌ invalid
# my_score = 1000  ✅ valid

# --- 2. STRING (str) ---
# A string stores text.
text1 = 'This is a sentence'
text2 = "This is also a sentence"

# Tip:
# Use single quotes or double quotes around text.

# --- 3. BOOLEAN (bool) ---
# A boolean only has two values: True or False.
variable_true = True
variable_false = False

# Tip:
# Python is case-sensitive.
# true  ❌ wrong
# True  ✅ correct

# ====================================
# 📅 DAY 2 - 09 September 2026
# ====================================

# --- 4. ARITHMETIC OPERATORS ---
# + addition
# - subtraction
# * multiplication
# / division
# % modulus (remainder)
# ** exponent

# Example:
a = 2
b = 3
c = a + b
print(c)  # 5

# --- 5. AUGMENTED ASSIGNMENT ---
# Instead of writing a = a + 3, we can write a += 3

x = 10
x += 3    # x = 13
x -= 2    # x = 11
x *= 4    # x = 44
x /= 2    # x = 22.0
x %= 5    # x = 2.0

# --- 6. MODULUS OPERATOR (%) ---
# % returns the remainder of division.
remainder = 10 % 3  # 10 / 3 = 3 remainder 1

# Common use:
# number % 2 == 0 -> even number
# number % 2 != 0 -> odd number

# --- 7. COMPARISON OPERATORS ---
# They compare two values and return True or False.
# == equal to
# != not equal to
# > greater than
# < less than
# >= greater than or equal to
# <= less than or equal to

print(1 == 2)  # False
print(1 == 1)  # True
print(1 != 2)  # True
print(1 > 2)   # False
print(1 < 2)   # True
print(1 >= 2)  # False
print(1 <= 2)  # True

# ====================================
# 📅 DAY 3 - 10 September 2026
# ====================================

# --- 8. LOGICAL OPERATORS ---
# and -> True if both are True
# or  -> True if at least one is True
# not -> reverses the result

result1 = (13 > 12 and 12 < 13)   # True
result2 = (13 > 12 or 13 < 12)    # True
result3 = not (13 < 12)           # True

# --- 9. DE MORGAN'S LAWS ---
# not (A and B) == (not A) or (not B)
# not (A or B)  == (not A) and (not B)

# Example 1:
number = 15
result = not (number >= 1 and number <= 10)
# This is the same as: number < 1 or number > 10
print(result)  # True

# Example 2:
is_student = False
is_employed = False
result2 = not (is_student or is_employed)
print(result2)  # True

# ====================================
# 📅 DAY 4 - 11 September 2026
# ====================================

# --- 10. IF STATEMENTS ---
# An if statement runs code only when a condition is True.

# Syntax:
# if condition:
#     code here
# elif another_condition:
#     code here
# else:
#     code here

age = 20
if age > 18:
    status = "Adult"
else:
    status = "Child"
print(status)  # Adult

# Example with elif:
score = 75
if score >= 90:
    grade = "A"
elif score >= 50:
    grade = "B"
else:
    grade = "C"
print(grade)  # B

# --- 11. NESTED IF STATEMENTS ---
# You can put if statements inside other if statements.

age = 20
has_license = True

if age > 18:
    if has_license:
        print("You can drive")
    else:
        print("Get a license first")
else:
    print("Too young to drive")

# ====================================
# 📅 DAY 5 - 12 September 2026
# ====================================

# --- 12. INPUT() ---
# input() gets text from the user.
# It always returns a string.

# Example:
# name = input("Enter your name: ")
# print("Hello " + name)

# --- 13. TYPE CONVERSION ---
# int()  -> integer
# float() -> decimal number
# str() -> string
# bool() -> boolean

# Example:
# age = int(input("Enter your age: "))
# price = float(input("Enter price: "))

# --- 14. IMPORTANT TIP ---
# "5" + "5" = "55"  # string concatenation
# 5 + 5 = 10        # numeric addition

# So if you want to add numbers from user input, convert them first.

# ====================================
# 📅 DAY 6 - 13 September 2026
# ====================================

# --- 15. WHILE LOOP ---
# A while loop runs while a condition is True.

# Syntax:
# while condition:
#     code

# Example:
count = 1
while count <= 5:
    print(count)
    count += 1

# --- 16. FOR LOOP ---
# A for loop is used to repeat code over a sequence.

# Example:
for i in range(5):
    print(i)  # 0, 1, 2, 3, 4

# ====================================
# 📅 DAY 7 - 14 September 2026
# ====================================

# --- 17. BREAK AND CONTINUE ---
# continue -> skip the current iteration
# break -> stop the loop completely

# Continue example:
for i in range(10):
    if i % 2 == 0:
        continue
    print(i)  # 1, 3, 5, 7, 9

# Break example:
for i in range(10):
    if i == 6:
        break
    print(i)  # 0, 1, 2, 3, 4, 5

# ====================================
# 📅 DAY 8 - 15 September 2026
# ====================================

# --- 18. RANGE() ---
# range(stop) -> starts at 0 and goes up to stop - 1
# range(start, stop) -> starts at start and goes to stop - 1
# range(start, stop, step) -> use custom step size

for i in range(5):
    print(i)

for i in range(2, 6):
    print(i)

for i in range(1, 10, 2):
    print(i)

for i in range(10, 0, -2):
    print(i)

# ====================================
# 📅 DAY 9 - 16 September 2026
# ====================================

# --- 19. NESTED LOOPS ---
# A nested loop is a loop inside another loop.

for x in range(2):
    for y in range(2):
        print(x, y)

# Output:
# 0 0
# 0 1
# 1 0
# 1 1

# How it works:
# The outer loop runs first.
# For each outer loop value, the inner loop runs completely.
# So the inner loop is repeated many times.

# ====================================
# 📅 DAY 10 - 17 September 2026
# ====================================

# --- 20. FUNCTIONS (def) ---
# A function is a reusable block of code.
# It helps us organize code and avoid repetition.

# Syntax:
# def function_name(parameters):
#     code to run
#     return result (optional)

# Example 1: simple function

def greet(name):
    print(f"Hello {name}")

# Call the function
greet("Pablo")

# Example 2: function that returns a value

def add(a, b):
    return a + b

result = add(5, 7)
print(result)  # 12

# Example 3: function with no parameters

def say_hello():
    print("Hello world")

say_hello()

# Important points:
# - def starts a function definition
# - function_name should be descriptive
# - parameters are values passed into the function
# - return sends a value back to the caller
# - A function is called by writing its name followed by parentheses

# Real-life analogy:
# A function is like a machine.
# Input -> process -> output

# ====================================
# 📅 DAY 11 - 18 September 2026
# ====================================

# --- 21. RETURN STATEMENT ---
# The return statement sends a value back to the caller.
# It is used to get output from a function.

# Syntax:
# def function_name():
#     return value

# Example:
def add_numbers(a, b):
    return a + b

result = add_numbers(2, 3)
print(result)  # 5

# Another example:
def is_even(n):
    return n % 2 == 0

print(is_even(4))  # True
print(is_even(7))  # False

# print() vs return
# print() = shows text on the screen, but you cannot use it later
# return = gives the value back so you can store it in a variable

# Example:
def with_print():
    print(10)

# This does not return a useful value:
def with_return():
    return 10

x = with_print()   # x = None
y = with_return()  # y = 10
print(x)
print(y)

# Tip:
# Return ends the function immediately.
# If no return is used, the function returns None by default.

# ====================================
# 📅 DAY 12 - 19 September 2026
# ====================================

# --- 22. DEFAULT PARAMETERS ---
# A default parameter is used when no argument is supplied.

# Correct:
def greet_with_default(name, greeting="Hello"):
    return f"{greeting}, {name}!"

print(greet_with_default("Pablo"))                  # Hello, Pablo!
print(greet_with_default("Pablo", "Good morning")) # Good morning, Pablo!

# name is a required parameter.
# greeting is a default parameter.

# Incorrect:
# def greet(greeting="Hello", name):
#     return f"{greeting}, {name}!"

# This causes a SyntaxError because a required parameter
# cannot come after a default parameter.

# Rule:
# Required parameters must come first.
# Default parameters come after them.

# Another example:
def introduce(name, age=18):
    return f"My name is {name} and I am {age} years old."

print(introduce("Pablo"))      # Uses the default age: 18
print(introduce("Pablo", 20))  # Uses the provided age: 20

# Summary:
# - A default parameter already has a value.
# - You can replace the default by passing another argument.
# - Required parameters must be written before default parameters.

# ====================================
# 📅 DAY 13 - 20 September 2026
# ====================================

# --- 23. LIST BASICS ---
# A list stores multiple values in square brackets.
# Lists are ordered, changeable, and indexed from 0.

fruits = ["apple", "banana", "orange"]
numbers = [10, 20, 30, 40]
mixed = [1, "hello", True, 3.6]
empty_list = []

print(fruits)
print(len(numbers))  # 4

# ====================================
# 📅 DAY 14 - 21 September 2026
# ====================================

# --- 24. ACCESSING LIST ITEMS ---
# Indexing starts at 0, not 1.

letters = ["a", "b", "c", "d", "e"]
print(letters[0])   # a: first item
print(letters[2])   # c: third item
print(letters[-1])  # e: last item

# The last item can also be accessed with:
# letters[len(letters) - 1]

# --- 25. MODIFYING LIST ITEMS ---
# Use an index to replace an item.

fruits = ["apple", "banana", "cherry"]
fruits[1] = "orange"
print(fruits)  # ['apple', 'orange', 'cherry']

# --- 26. LOOPING THROUGH A LIST ---
# Loop directly through the values when you do not need indexes.

for fruit in fruits:
    print(fruit)

# Use range(len(list)) when you need the index.
for index in range(len(fruits)):
    print(index, fruits[index])

# enumerate() is a cleaner way to get both the index and value.
for index, fruit in enumerate(fruits):
    print(index, fruit)

# --- 27. LIST LENGTH ---
# len() returns the number of items in a list.
print(len(fruits))  # 3

# ====================================
# 📅 DAY 15 - 22 September 2026
# ====================================

# --- 28. BASIC LIST METHODS ---
# These are common built-in methods for lists.

# append(element): adds an element to the end of the list
numbers = [1, 2, 3]
numbers.append(4)
print(numbers)  # [1, 2, 3, 4]

# clear(): removes all elements from the list
numbers.clear()
print(numbers)  # []

# pop(index): removes and returns the element at the specified index
numbers = [10, 20, 30]
last_item = numbers.pop()
print(last_item)  # 30
print(numbers)    # [10, 20]

# reverse(): reverses the order of the list
letters = ["a", "b", "c"]
letters.reverse()
print(letters)  # ['c', 'b', 'a']

# sort(): sorts the list in ascending order
scores = [7, 3, 9, 1]
scores.sort()
print(scores)  # [1, 3, 7, 9]

# cloning a list [:]
fruits = ["apple", "banana", "orange"]
fruits_copy = fruits[:]
fruits_copy.append("potatoes")
print(fruits_copy)  # ['apple', 'banana', 'orange', 'potatoes']

# Creating aliases (variables that point to the same list)
colors = ['red', 'orange', 'purple']
hues = colors
hues.append('blue')
print(hues)  # ['red', 'orange', 'purple', 'blue']
print(colors)  # ['red', 'orange', 'purple', 'blue']

# ====================================
# 📅 DAY 16 - 23 September 2026
# ====================================

# --- 29. TUPLES ---
# A tuple is an immutable (read-only) data structure.
# It is created using parentheses ().
# You access elements using indexing, including negative indexing.

coordinates = (67, 678)

# Accessing elements
x = coordinates[0]  # 67
y = coordinates[1]  # 678

# LIST vs TUPLE
my_list = [1, 2, 3]     # Mutable (can change)
my_tuple = (1, 2, 3)    # Immutable (cannot change)

my_list[0] = 10  # This works
# my_tuple[0] = 10  # This does not work

# TIP:
# Use a list when you need to change it.
# Use a tuple when you want it to stay fixed.

# ====================================
# 📅 DAY 17 - 24 September 2026
# ====================================

# --- 30. ENUMERATE() ---
# enumerate() allows looping through a sequence
# while keeping track of the index of each item.

fruits = ["apple", "banana", "orange"]

for index, fruit in enumerate(fruits):
    print(f"Index {index}: {fruit}")

# Output:
# Index 0: apple
# Index 1: banana
# Index 2: orange

# --- 31. STRING METHODS ---
# String methods can be used to perform actions on strings.

# lower(): converts a string to lowercase
text = "HELLO"
print(text.lower())  # hello

# --- 32. ITERATING OVER STRINGS ---
# A string is a sequence of characters.
# You can loop through a string one character at a time.

text = "Hello"

for character in text:
    print(character)

# You can also iterate through a string using its index.
for index in range(len(text)):
    print(text[index])

# ====================================
# 📅 DAY 18 - 25 September 2026
# ====================================

# --- 33. JOINING A LIST INTO A STRING ---
# join() combines the items in a list into one string.
# The string before .join() is used as the separator.

words = ["Hello", "World", "Python"]
text = " ".join(words)
print(text)  # Hello World Python

fruits = ["apple", "banana", "cherry"]
line = ",".join(fruits)
print(line)  # apple,banana,cherry

# --- 34. LIST SLICING ---
# Slicing extracts a portion of a list.
# The start index is included, but the stop index is excluded.

numbers = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]

# Basic slicing
print(numbers[2:6])  # [2, 3, 4, 5]

# Omitting start begins from index 0
print(numbers[:5])  # [0, 1, 2, 3, 4]

# Omitting stop goes until the end
print(numbers[5:])  # [5, 6, 7, 8, 9]

# Syntax:
# list[start:stop]
# start is inclusive, stop is exclusive

# ====================================
# 📅 DAY 19 - 26 September 2026
# ====================================

# --- 35. LIST MANIPULATION OPERATORS ---
# + combines lists; * repeats a list.

list1 = [1, 2, 3]
list2 = [4, 5, 6]
combined = list1 + list2
print(combined)  # [1, 2, 3, 4, 5, 6]

numbers = [1, 2]
repeated = numbers * 3
print(repeated)  # [1, 2, 1, 2, 1, 2]

# --- 36. SLICING WITH STEP ---
# Syntax: list[start:stop:step]
# start is inclusive
# stop is exclusive
# step controls the jump size

numbers = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
print(numbers[1:8:2])  # [1, 3, 5, 7]
print(numbers[2:9:3])  # [2, 5, 8]
print(numbers[-3:])    # [7, 8, 9]
print(numbers[:-2])    # [0, 1, 2, 3, 4, 5, 6, 7]
print(numbers[::-1])   # [9, 8, 7, 6, 5, 4, 3, 2, 1, 0]

# Key points:
# - Negative indexes count from the end of the list.
# - Empty space before first : means "start from beginning".
# - Empty space between : means "go until the end".
# - Negative step reverses the order.

# ====================================
# 📅 DAY 20 - 27 September 2026
# ====================================

# --- 37. MEMBERSHIP OPERATORS ---
# Check if an element exists in a list.
# element in list        -> True if the element is in the list.
# element not in list    -> True if the element is not in the list.

fruits = ["apple", "banana", "cherry"]

print("banana" in fruits)     # True
print("mango" in fruits)      # False
print("mango" not in fruits)  # True
print("banana" not in fruits) # False

# --- 38. LIST OPERATIONS REVIEW ---
# + combines two lists into a new list.
# * repeats a list a specified number of times.

list1 = [1, 2, 3]
list2 = [4, 5, 6]
combined = list1 + list2
print(combined)  # [1, 2, 3, 4, 5, 6]

numbers = [1, 2] * 3
print(numbers)  # [1, 2, 1, 2, 1, 2]

# Key points:
# - in checks whether an element is present.
# - not in checks whether an element is absent.
# - + combines lists.
# - * repeats list elements.

# ====================================
# 📅 DAY 21 - 03 October 2026
# ====================================

# --- 39. F-STRINGS ---
# F-strings provide a clean way to insert variables into strings.
# They use curly braces {} to embed expressions.

# Basic usage:
name = "Mpho"
age = 21
print(f"My name is {name} and I am {age} years old")
# Output: My name is Mpho and I am 21 years old

# ========================================
# --- 40. F-STRING FORMATTING OPTIONS ---
# ========================================

# 1️⃣ PADDING WITH ZEROS
# Useful for formatting numbers with leading zeros.
score = 7
print(f"Zero-padded: {score:03}")
# Output: Zero-padded: 007

# 2️⃣ CONTROLLING SIGNS (for positive/negative numbers)
pos = 42
neg = -21
print(f"Positive with sign: {pos:+}")
# Output: Positive with sign: +42

print(f"Negative with sign: {neg:+}")
# Output: Negative with sign: -21

# 3️⃣ ALIGNMENT (Left, Right, Center)
# < = left-align, > = right-align, ^ = center-align
word = "Hello"

left_aligned = f"{word:-<11}"
print(f"Left-aligned: {left_aligned}")
# Output: Left-aligned: Hello------

right_aligned = f"{word:*>11}"
print(f"Right-aligned: {right_aligned}")
# Output: Right-aligned: ******Hello

center_aligned = f"{word:~^11}"
print(f"Center-aligned: {center_aligned}")
# Output: Center-aligned: ~~~Hello~~~

# 4️⃣ WIDTH SPECIFICATION
# Pads the value to a minimum width (default is spaces).
print(f"Width 10: |{word:10}|")
# Output: Width 10: |Hello     |

# 5️⃣ GROUPING WITH SEPARATORS
# Use commas or underscores for thousands separators.
salary = 1234567
print(f"With commas: ${salary:,}")
# Output: With commas: $1,234,567

print(f"With underscores: {salary:_}")
# Output: With underscores: 1_234_567

# 6️⃣ DECIMAL PLACES (for floats)
pi = 3.14159265
print(f"Pi with 2 decimals: {pi:.2f}")
# Output: Pi with 2 decimals: 3.14

print(f"Pi with 4 decimals: {pi:.4f}")
# Output: Pi with 4 decimals: 3.1416

# ========================================
# --- 41. KEY POINTS ABOUT F-STRINGS ---
# ========================================

# The colon : separates the variable from the format spec.
# Syntax: f"{variable:format_spec}"
#
# Format spec components:
#   - Alignment: <, >, ^
#   - Fill character: any character before alignment
#   - Width: minimum field width
#   - Type: d, f, b, x, % e

# ====================================
# 📅 DAY 22 - 22 October 2026
# ====================================

# --- 42. DICTIONARIES & NESTED DICTIONARIES ---
# A dictionary stores data as key-value pairs.
# Dictionaries in Python can be modified after creation.
# You can add new key-value pairs, update existing ones, or delete them.

# Example:
student = {
    "name": "Pablo",
    "age": 20,
    "course": "Python"
}

print(student)
print(student["name"])
print(student["age"])

# Add a new key-value pair:
student["city"] = "Lagos"
# Another way to add a new value is by using update()
my_dict = {"name": "Alice", "age": 30, "city": "New York"}
my_dict.update({"country": "USA"})
# Output
my_dict = {"name": "Alice", "age": 30, "city": "New York" , "country" : "USA"}

# Checking if a key exists in a dictionary 
my_dict = {"name": "Alice", "age": 30, "city": "New York"}
print("name" in my_dict)  # Check if a key exists, outputs True


# Update an existing value:
student["age"] = 21

# Another way to update a value is by using update()
my_dict = {"name": "Alice", "age": 30, "city": "New York"}
my_dict.update({"age": 31})
# Output
my_dict = {"name": "Alice", "age": 31, "city": "New York"}

# Delete a key:
student.pop("course")

# Access values by key:
# student["name"] -> "Pablo"

# Loop through keys:
for key in student:
    print(key)

# Loop through values:
for value in student.values():
    print(value)

# Loop through key-value pairs:
for key, value in student.items():
    print(key, value)

# Nested dictionary example:
student_profile = {
    "name": "Pablo",
    "grades": {
        "math": 90,
        "science": 85
    }
}

print(student_profile["grades"]["math"])

# Summary:
# - A dictionary uses {}
# - Each item is a key-value pair
# - Keys are unique
# - You can add, update, and delete entries
# - Dictionaries are useful for storing related data

# --- 43. NESTED DICTIONARY ACCESS ---
# A nested dictionary is a dictionary within a dictionary, useful for organizing complex data structures.

students = {
    "Alice": {"age": 20, "grade": "A"},
    "Bob": {"age": 22, "grade": "B"}
}

# Accessing nested values
print(students["Alice"]["age"])  # Output: 20

# Adding to nested dictionary
students["Alice"]["major"] = "Math"

# ====================================
# 📅 DAY 23 - 12 October 2026
# ====================================

# --- 44. CONSTANTS ---
# In Python, constants are variables whose values should not be changed during program execution.
# Python uses a naming convention to indicate constants.

# Write constant names in all uppercase letters, using underscores to separate words:
PI = 3.14159
HOURS_IN_A_DAY = 24
MAX_USERS = 100

# This is a convention only - Python doesn't enforce immutability,
# but it signals to other developers that these values should remain unchanged.

# --- 45. MULTIPLE ASSIGNMENT ---
# Assign multiple values at once

a, b, c = 1, 2, 3
print(a, b, c)

# Assign the same value to multiple variables:
x = y = z = 10
print(x, y, z)

# Unpack values from a list:
first, second, third = [1, 2, 3]
print(first, second, third)

# ====================================
# 📅 DAY 24 - 13 October 2026
# ====================================

# --- 46. SETS ---
# A set stores unique values.
# It is unordered and does not keep duplicates.

numbers = [1, 2, 2, 3, 4, 4, 5]
unique_numbers = set(numbers)
print(unique_numbers)  # {1, 2, 3, 4, 5}

# Common set operations:
# add() -> adds an item
# remove() -> removes an item
# union() -> combines sets
# intersection() -> common items
# difference() -> items in one set but not another

set_a = {1, 2, 3, 4}
set_b = {3, 4, 5, 6}
print(set_a | set_b)   # union
print(set_a & set_b)   # intersection
print(set_a - set_b)   # difference

# --- 47. LIST COMPREHENSIONS ---
# A list comprehension is a short way to create a list.

squares = [n * n for n in range(1, 6)]
print(squares)  # [1, 4, 9, 16, 25]

evens = [n for n in range(1, 11) if n % 2 == 0]
print(evens)  # [2, 4, 6, 8, 10]

# --- 48. LOOPING THROUGH A DICTIONARY ---
# Looping through a dictionary allows you to access each key-value pair and perform operations on them.
# Python provides several ways to iterate through dictionaries, making it easy to work with their contents.

# Looping through keys:
my_dict = {'name': 'Alice', 'age': 30, 'city': 'New York'}

for key in my_dict:
    print(key)

# Output:
# name
# age
# city

# Looping through values:
for value in my_dict.values():
    print(value)

# Output:
# Alice
# 30
# New York

# Looping through key-value pairs:
for key, value in my_dict.items():
    print(f'{key}: {value}')

# Output:
# name: Alice
# age: 30
# city: New York

# --- 49. DICTIONARY REVIEW ---
# Dictionary methods help you access values safely and cleanly.

student = {
    "name": "Pablo",
    "age": 21,
    "course": "Python"
}

print(student.get("name"))  # Pablo
print(student.keys())
print(student.values())
print(student.items())

# --- 50. PRACTICE EXERCISES ---
# 1. Create a set from a list with duplicate values.
# 2. Use a list comprehension to make a list of squares from 1 to 10.
# 3. Create a dictionary of your favorite foods and prices.
# 4. Use student.get() to safely get a value that may not exist.

# Summary:
# - Sets are useful when you need unique values.
# - List comprehensions make code shorter and readable.
# - Dictionaries are still one of the most useful data structures in Python.

# ====================================
# 📅 DAY 25 - 14 October 2026
# ====================================

# --- 51. PLACEHOLDERS ---
# A placeholder variable holds a value temporarily and is commonly represented by an underscore _ in Python.

# Using underscore in loops when the loop variable isn't needed:
# Example 1
for _ in range(5):
    print("Looping")

# Example 2
# Using multiple underscores to ignore values during unpacking:

data = (1, 2, 3, 4, 5)
first, _, _, _, last = data
print(first)  # Output: 1
print(last)   # Output: 5

# --- 52. round() FUNCTION ---
# The round() function rounds numbers to the nearest value

# Syntax:
# round(number, ndigits)
# number: The value to round
# ndigits: Decimal places to keep (optional)

print(round(4.567))      # 5
print(round(4.567, 2))   # 4.57
print(round(456.78, -1)) # 460

# Python rounds halfway cases to the nearest even number (banker's rounding):
print(round(2.5))  # 2 (rounds down — 2 is even)
print(round(3.5))  # 4 (rounds up — 4 is even)

# --- 53. list() ---
# The list() function converts an iterable (tuple, string, range, set, dict keys, generator, map, zip, etc.)
# into a new list. Useful to materialize iterators or to make a shallow copy of a sequence.

# Casting a tuple to a list:
my_tuple = (1, 2, 3)
my_list = list(my_tuple)
print(my_list)  # [1, 2, 3]

# Casting a string splits it into individual characters:
my_string = "hello"
my_list = list(my_string)
print(my_list)  # ['h', 'e', 'l', 'l', 'o']

# Casting a range to a list gives all the numbers at once:
my_range = range(5)
my_list = list(my_range)
print(my_list)  # [0, 1, 2, 3, 4]

# Casting a set to a list (note: sets are unordered):
my_set = {3, 1, 2}
my_list = list(my_set)
print(my_list)  # order may vary: [1, 2, 3]

# Casting a dict returns a list of its keys by default:
my_dict = {'a': 1, 'b': 2}
keys_list = list(my_dict)
print(keys_list)  # ['a', 'b']

# Casting map/filter/zip/generator expressions consumes the iterator and returns a list:
mapped = map(lambda x: x * 2, range(5))
mapped_list = list(mapped)
print(mapped_list)  # [0, 2, 4, 6, 8]

z = zip([1, 2], ['a', 'b'])
print(list(z))  # [(1, 'a'), (2, 'b')]

# Important notes and common pitfalls:
# - list(some_iterable) creates a new list (shallow copy) — it does not alias the original.
# - If you call list() on an iterator (e.g., generator, map, filter, zip), the iterator will be exhausted.
# - Casting a dict yields keys. Use list(dict.values()) or list(dict.items()) to get values or (key, value) pairs.
# - list(s) on a set or dict does not guarantee order (unless using Python 3.7+ where insertion order for dicts is preserved, but sets remain unordered).
# - For copying a list, list(old_list) or old_list[:] both create a shallow copy.

# Quick examples summarised:
old = [1, 2, 3]
copy1 = list(old)  # [1,2,3]
copy2 = old[:]     # [1,2,3]
alias = old        # points to same list

print(copy1, copy2, alias)

# ====================================
# 📅 DAY 26 - 25 October 2026
# ====================================

# --- 54. TERNARY OPERATORS ---
# A ternary operator is a concise, single-line shorthand for a standard if-else statement.
# It allows you to assign values or evaluate expressions compactly without writing multi-line blocks.

# Syntax:
# value_if_true if condition else value_if_false

# Example 1: Assigning to a variable
age = 20
status = "Eligible" if age >= 18 else "Not Eligible"
print(status)  # Eligible

# Example 2: Direct use inside a print statement
score = 75
print("Pass" if score >= 50 else "Fail")  # Pass

# --- 55. PRACTICE CHALLENGE: SCORE STATUS ---
# Create a program that takes an integer score from the user 
# and uses a ternary operator to determine the status:
# - Score >= 50 -> "Pass"
# - Score < 50 -> "Fail"

score = int(input("Enter your score: "))
status = "Pass" if score >= 50 else "Fail"
print(f"Status: {status}")

# ===================================
# 📅 DAY 27 - 26 October 2026
# ===================================

# --- 56. Indentation Errors ---
# In Python, proper indentation is crucial for defining the scope of blocks of code, such as loops, functions, and conditional statements.
# Incorrect indentation can lead to errors or unexpected behavior.
# These errors are known as IndentationError.

# Correct Indentation:
if x > 5:
    print("x is greater than 5")
else:
    print("x is not greater than 5")

# Incorrect Indentation:
if x > 5:
print("x is greater than 5")  # This will cause an IndentationError
else:
    print("x is not greater than 5")

# In the incorrect example, the print statement inside the if block is not properly indented, which will result in an IndentationError.
# Consistent and correct indentation is essential for writing valid Python code.

# ====================================
# 📅 DAY 28 - 27 October 2026
# ====================================

# --- 57. SETS & POP BEHAVIOR ---
# A set is an unordered collection of unique elements.
# Sets automatically remove duplicates and do not support indexing.

# Creating sets:
numbers = {1, 2, 3, 4, 5}
fruits = {"apple", "banana", "cherry"}
empty_set = set()  # Note: {} creates an empty dictionary, not an empty set!

# Automatic duplicate handling:
unique_set = {1, 2, 2, 3}
print(unique_set)  # Output: {1, 2, 3} (duplicate 2 is silently discarded)

# --- 58. LIST POP vs SET POP ---
# .pop() behaves differently depending on the data structure:

# On a List: Predictable. Removes and returns the LAST item.
sample_list = [10, 20, 30]
last_item = sample_list.pop()
print(last_item)     # Output: 30
print(sample_list)   # Output: [10, 20]

# On a Set: Arbitrary (Unpredictable).
# Because sets are unordered, .pop() removes and returns a random/arbitrary item.
sample_set = {"apple", "banana", "cherry"}
removed_item = sample_set.pop()

print(removed_item)  # Returns whatever item it pulled (e.g., 'banana')
print(sample_set)    # Set remaining with that item removed

# Key Takeaways:
# - Use list.pop() when you want to remove items in order or from the end.
# - Use set.pop() when you need to grab and remove an arbitrary item from a pool.
# - Never use set.pop() if you need to target a specific element!

# ====================================
# 📅 DAY 29 - 28 October 2026
# ====================================

# --- 59. SET MATHEMATICAL OPERATIONS ---
# Sets support mathematical operations for comparing and combining sets.

set1 = {1, 2, 3}
set2 = {3, 4, 5}

# Union (| or union()): Combines elements from both sets, excluding duplicates.
union_set = set1 | set2  # {1, 2, 3, 4, 5}

# Intersection (& or intersection()): Returns elements common to both sets.
intersection_set = set1 & set2  # {3}

# Difference (- or difference()): Returns elements in the first set but not in the second.
difference_set = set1 - set2  # {1, 2}

# Symmetric Difference (^ or symmetric_difference()):
# Returns elements in either set, but not in both.
symmetric_difference_set = set1 ^ set2  # {1, 2, 4, 5}

# --- 60. MATHEMATICAL OPERATIONS WITH MULTIPLE SETS ---
# You can extend operations across more than two sets.

set1 = {1, 2, 3}
set2 = {2, 3, 4}
set3 = {3, 4, 5}

# Intersection across multiple sets:
intersection_result = set1 & set2 & set3  # {3}
# Or using method syntax:
# intersection_result = set1.intersection(set2, set3)

# Difference across multiple sets:
set_a = {1, 2, 3, 4, 5}
set_b = {4, 5, 6}
set_c = {5, 6, 7}

difference_result = set_a - set_b - set_c  # {1, 2, 3}
# Or using method syntax:
# difference_result = set_a.difference(set_b, set_c)

# --- 61. ESSENTIAL SET REMOVAL METHODS ---

# discard(element): Removes the specified element if it exists.
# Does NOT raise an error if the element is not found.
my_set = {1, 2, 3}
my_set.discard(3)  # Removes 3
my_set.discard(4)  # No error, even though 4 is missing

# remove(element): Removes an element, but raises a KeyError if it doesn't exist.
my_set = {1, 2, 3}
my_set.remove(2)  # Removes 2
# my_set.remove(5) # ❌ KeyError!

# clear(): Removes all elements from the set, making it empty.
my_set = {1, 2, 3}
my_set.clear()  # Output: set()

# --- 62. CHECKING ELEMENT PRESENCE ---
# Use 'in' to check membership in O(1) time.

my_set = {1, 2, 3}
print(2 in my_set)  # True
print(4 in my_set)  # False

# ====================================
# 📅 DAY 30 - 29 October 2026
# ====================================

# --- 63. SUBSETS AND SUPERSETS ---
# A subset is a set where all its elements are contained within another set.
# A superset is a set that contains all the elements of another set.

# 1️Subsets (<= or issubset())
set1 = {1, 2}
set2 = {1, 2, 3}
is_subset = set1 <= set2  # True
# Method alternative: set1.issubset(set2)

# 2️ Proper Subsets (<)
# A proper subset means set1 is contained within set2, but set2 has at least one extra element.
set1 = {1, 2}
set2 = {1, 2}
is_proper_subset = set1 < set2  # False

# 3️Supersets (>= or issuperset())
set1 = {1, 2, 3}
set2 = {1, 2}
is_superset = set1 >= set2  # True
# Method alternative: set1.issuperset(set2)

# 4️Proper Supersets (>)
set1 = {1, 2, 3}
set2 = {1, 2}
is_proper_superset = set1 > set2  # True

# ====================================
# 📅 DAY 31 - 01 November 2026
# ====================================

# --- 64. GUARD CLAUSES ---
# A guard clause is an `if` statement at the very start of a function 
# that checks for errors or missing data and exits early using `return`.
# It prevents deep nesting (the "Pyramid of Doom") and keeps code clean.

# 1. The Core Pattern
def check_item(item_exists):
    # Guard clause: handle the error / missing condition first
    if not item_exists:
        print("Item not found.")
        return
    
    # Main logic stays flat and unindented
    print("Item processed successfully!")

# 2. Why Use Guard Clauses?
# - Stops invalid data immediately 
# - Keeps successful code aligned at the outer indentation level 
# - Avoids messy, deeply nested `if/else` blocks 

# ====================================
# 📅 DAY 36 - 03 November 2026
# ====================================

# --- 65. RECURSION ---
# A recursive function is a function that calls itself to solve smaller instances of a problem.
# Every recursive function must have two essential parts:
# 1. Base Case: Defines when the recursion should stop.
# 2. Recursive Step: Calls the function itself with a smaller input, bringing it towards the base case.

# Example 1: Factorial
def factorial(n):
    if n == 1:  # Base case
        return 1
    return n * factorial(n - 1)  # Recursive step

print(factorial(5))  # Output: 120

# Example 2: Recursive String Reversal
def recursive_reverse(s):
    if len(s) <= 1:  # Base case: empty or single character
        return s
    return recursive_reverse(s[1:]) + s[0]  # Recursive step

text = "hello"
result = recursive_reverse(text)
print(result)  # Output: olleh

# --- 66. ADVANCED SORTING WITH `key=lambda` ---
# The sorted() function can accept a `key` parameter (often a lambda function) 
# that extracts a comparison key from each element.

# 1. Sorting by Length:
names = ["Alice", "Bob", "Charlie", "Diana"]
sorted_names = sorted(names, key=lambda x: len(x))
print(sorted_names)  # ['Bob', 'Alice', 'Diana', 'Charlie']

# 2. Sorting Dictionaries by Value:
grades = {"Alice": 85, "Bob": 90, "Charlie": 78}
sorted_grades = sorted(grades.items(), key=lambda x: x[1])
print(sorted_grades)  # [('Charlie', 78), ('Alice', 85), ('Bob', 90)]

# 3. Sorting Numbers by Absolute Value:
numbers = [-10, 15, -20, 25]
sorted_numbers = sorted(numbers, key=lambda x: abs(x))
print(sorted_numbers)  # [-10, 15, -20, 25]

# 4. Sorting Tuples by Multiple Criteria:
data = [("Alice", 25), ("Bob", 30), ("Charlie", 25)]
sorted_data = sorted(data, key=lambda x: (x[1], x[0]))
print(sorted_data)  # [('Alice', 25), ('Charlie', 25), ('Bob', 30)]

# --- 67. CONDITIONAL LOGIC IN LAMBDA FUNCTIONS ---
# Lambda functions can include conditional logic using ternary operator syntax:
# Syntax: lambda arguments: value_if_true if condition else value_if_false

is_adult = lambda age: "Adult" if age >= 18 else "Minor"
print(is_adult(20))  # Adult
print(is_adult(15))  # Minor

# ====================================
# 📅 DAY 38 - 10 November 2026
# ====================================

# --- 68. EXCEPTION HANDLING (`try-except`) ---
# Exception handling allows programs to catch errors and prevent crashes
# when unexpected issues occur during execution.

# Syntax:
# try:
#     # Code that might cause an exception (risky code)
# except ExceptionType:
#     # Code to handle the exception

# Common exception types:
# - ValueError: Raised when a function receives an appropriate type but inappropriate value.
# - TypeError: Raised when an operation is applied to an object of inappropriate type.
# - ZeroDivisionError: Raised when division or modulo by zero happens.

# Example with ValueError:
try:
    num = int("abc")  # Raises ValueError
except ValueError:
    print("Invalid input! Please enter a number.")

# ====================================
# 📅 DAY 39 - 13 November 2026
# ====================================

# --- 69. filter() FUNCTION ---
# filter() takes two arguments:
# 1. A function that returns True/False for each item
# 2. A sequence of items to filter
# It keeps only the items where the function returns True.

def is_even(n):
    return n % 2 == 0

numbers = [1, 2, 3, 4, 5, 6]
even_numbers = filter(is_even, numbers)
print(list(even_numbers))
# Output: [2, 4, 6]

# Using a lambda function for simple filtering:
numbers = [1, 2, 3, 4, 5, 6]
even_numbers = filter(lambda n: n % 2 == 0, numbers)
print(list(even_numbers))
# Output: [2, 4, 6]

# Filter works with any data type:
words = ["apple", "banana", "cherry", "date"]
long_words = filter(lambda word: len(word) > 5, words)
print(list(long_words))
# Output: ["banana", "cherry"]

# --- 70. map() FUNCTION ---
# map() applies a function to every item in a sequence and returns the results.

def square(n):
    return n * n

numbers = [1, 2, 3, 4, 5]
squared_numbers = map(square, numbers)
print(list(squared_numbers))
# Output: [1, 4, 9, 16, 25]

# Using a lambda function with map():
numbers = [1, 2, 3, 4, 5]
squared_numbers = map(lambda n: n * n, numbers)
print(list(squared_numbers))
# Output: [1, 4, 9, 16, 25]

# Note:
# map() works with any type of data, not just numbers.

# --- 71. MULTIPLE EXCEPT BLOCKS ---
# Handle different types of exceptions using multiple `except` blocks.

try:
    number = int(input("Enter a number: "))
    result = 10 / number
    print(result)
except ValueError:
    print("That's not a valid number!")
except ZeroDivisionError:
    print("Cannot divide by zero!")

# Catch multiple exception types in a single `except` block:
try:
    # Some code
    pass
except (ValueError, TypeError):
    print("Invalid input type!")

# Rule:
# Always place more specific exceptions before more general ones
# in the order of `except` blocks.

# --- 72. try-except BLOCK OVERVIEW ---
# The try-except block handles exceptions and prevents program crashes.
# Place risky code in the `try` block and error handling in the `except` block.

try:
    # Code that might cause an exception
    pass
except Exception:
    # Code to handle the exception
    pass
# ====================================
# 📅 DAY 40 - 16–17 November 2026
# ====================================

# --- 73. OOP FOUNDATIONS: CLASSES, OBJECTS & MODULES ---
# Object-Oriented Programming (OOP) organizes code around objects
# that combine data (attributes) and behaviors (methods).
# Analogy: A class is the blueprint; an object (instance) is built from it.
# Class names use PascalCase. You can also import a class from another file.

class Car:
    pass  # placeholder body so Python doesn't raise an IndentationError

my_car = Car()
print(type(my_car))  # <class '__main__.Car'>

# Importing a class from another module (e.g., car.py):
# from car import Car

# --- 74. CLASS ATTRIBUTES vs. INSTANCE ATTRIBUTES ---
# Class attributes are defined on the class and shared by instances.
# Instance attributes hold data specific to an individual object.

class Dog:
    species = "Canis familiaris"  # Class attribute (shared)

print(Dog.species)  # Canis familiaris

dog1 = Dog()
dog2 = Dog()

# Setting attributes directly on instances:
dog1.name = "Nicky"
dog1.breed = "Siberian Husky"

dog2.name = "Teemon"
dog2.breed = "Shu'ali"

print(f"{dog1.name} is a {dog1.breed}")  # Nicky is a Siberian Husky
print(f"Species: {Dog.species}")        # Species: Canis familiaris

class School:
    school_name = "Python Academy"

    def __init__(self, student_name):
        self.student_name = student_name  # Instance attribute

s1 = School("Alice")
s2 = School("Bob")

# Updating the class attribute updates it for instances that haven't overridden it:
School.school_name = "Python High School"
print(s1.school_name)  # Python High School

# ====================================
# 📅 DAY 41 - 18 & 20 November 2026
# ====================================

# --- 75. CONSTRUCTORS (`__init__`), DEFAULT PARAMETERS & METHODS ---
# `__init__` runs automatically when creating an object to set initial state.
# Methods are functions inside a class; `self` refers to the current instance
# (Python passes `self` automatically when calling `obj.method()`).

class Cat:
    def __init__(self, name, age=1):
        self.name = name
        self.age = age

    def greet(self):
        print(f"Meow, I am {self.name} ({self.age}).")

    def add(self, a, b):
        return a + b

    def multiply(self, a, b):
        result = a * b
        print(f"{a} x {b} = {result}")
        return result

fluffy = Cat("Fluffy", 3)
whiskers = Cat("Whiskers")  # Uses default age=1

whiskers.greet()
print(whiskers.add(5, 3))       # 8
print(whiskers.multiply(4, 7))  # 28

# --- 76. STATEFUL OBJECTS ---
# Methods can read and update attributes stored on `self` across calls.

class Calculator:
    def __init__(self):
        self.result = 0

    def add(self, number):
        self.result += number
        return self.result

    def subtract(self, number):
        self.result -= number
        return self.result

    def multiply(self, number):
        self.result *= number
        return self.result

    def divide(self, number):
        if number == 0:
            print("Error: Division by zero")
            return self.result
        self.result /= number
        return self.result

    def clear(self):
        self.result = 0

    def get_result(self):
        return self.result

calc = Calculator()
calc.add(5)         # 5
calc.multiply(3)    # 15
calc.divide(0)      # Error: Division by zero

# ====================================
# 📅 DAY 42 - 20 November 2026
# ====================================

# --- 77. `@classmethod` AND `@staticmethod` ---
# `@classmethod` takes `cls` (the class) as its first argument.
#   Good for class-level state or alternative constructors.
# `@staticmethod` takes neither `self` nor `cls`.
#   Good for standalone helper functions grouped inside a class.

class SchoolStudent:
    school_name = "Python Academy"
    student_count = 0

    def __init__(self, name):
        self.name = name
        SchoolStudent.student_count += 1

    @classmethod
    def get_school_info(cls):
        return f"School: {cls.school_name}, Students: {cls.student_count}"

    @classmethod
    def create_guest_student(cls):
        return cls("Guest")

class MathHelper:
    @staticmethod
    def add(a, b):
        return a + b

    @staticmethod
    def is_even(number):
        return number % 2 == 0

info = SchoolStudent.get_school_info()
guest = SchoolStudent.create_guest_student()

print(MathHelper.add(5, 3))    # 8
print(MathHelper.is_even(10))  # True

# --- 78. DECORATORS (`@`) AND `@property` ---
# A decorator wraps a function to add behavior without changing its core code.
# `@property` exposes a method as an attribute (no parentheses);
# `@<prop>.setter` validates/controls assignment (store internal data in e.g. `self._age`).

def my_decorator(func):
    def wrapper():
        print("Before function runs")
        func()
        print("After function runs")
    return wrapper

@my_decorator
def say_hello():
    print("Hello!")

say_hello()

class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age  # Triggers @age.setter

    @property
    def age(self):
        return self._age

    @age.setter
    def age(self, value):
        if value < 0:
            raise ValueError("Age cannot be negative")
        self._age = value

class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height

    @property
    def area(self):
        return self.width * self.height

person = Person("Alice", 30)
print(person.age)   # 30
person.age = 31     # Uses setter
print(person.age)   # 31

rect = Rectangle(5, 3)
print(rect.area)    # 15 (computed property)

# ====================================
# 📅 DAY 43 - 21 November 2026
# ====================================

# --- 79. ENCAPSULATION & UNDERSCORE CONVENTIONS (`_attr` vs. `__attr`) ---
# Underscores signal that an attribute is meant for internal/protected use
# rather than direct access from outside the class:
# - Single underscore (`_attribute`): convention for "protected" / internal use.
# - Double underscore (`__attribute`): "private" attribute that triggers name mangling
#   (Python renames it internally to `_ClassName__attribute`).

class PersonProtected:
    def __init__(self, name, age):
        self._name = name  # "protected" - internal use
        self._age = age    # "protected" - internal use

# --- 80. GETTER & SETTER ACCESSOR METHODS ---
# Accessor methods (`get_...` / `set_...`) control how internal attributes
# are read or updated (for example, validating values before saving).

class Person:
    def __init__(self, name, age):
        self.__name = name  # "private" - gets name mangled
        self.__age = age    # "private" - gets name mangled

    def get_name(self):
        return self.__name

    def set_age(self, age):
        if age >= 0:
            self.__age = age
        else:
            print("Age must be positive!")

person = Person("Bob", 25)
print(person.get_name())  # Bob
person.set_age(30)
person.set_age(-5)        # Age must be positive!

# --- 81. NAME MANGLING WITH DOUBLE UNDERSCORES ---
# Direct access using `person.__name` raises an AttributeError because of name mangling,
# though `_Person__name` still exists under the hood (discouraged in practice).

# This doesn't work:
# print(person.__name)  # AttributeError

# This works (discouraged):
# print(person._Person__name)  # Bob

# ====================================
# 📅 DAY 44 - 22 November 2026
# ====================================

# --- 82. INHERITANCE (`class Child(Parent):`) ---
# Inheritance allows a child class to inherit attributes and methods
# from a parent class using `class Child(Parent):` syntax.

class Animal:
    def __init__(self, name):
        self.name = name

    def info(self):
        print(f"I am {self.name}, an animal")

# Child class inheriting everything from Animal:
class DogInherited(Animal):
    pass

buddy = DogInherited("Buddy")
buddy.info()  # Output: I am Buddy, an animal

# Adding new methods to a child class while keeping inherited ones:
class DogWithBark(Animal):
    def bark(self):
        print(f"{self.name} says Woof!")

dog_bark = DogWithBark("Buddy")
dog_bark.info()  # Inherited method
dog_bark.bark()  # New child method

# --- 83. USING `super()` IN CONSTRUCTORS (`__init__`) ---
# `super()` lets a child class call methods from its parent class,
# extending functionality instead of replacing it.

class AnimalWithSuper:
    def __init__(self, name):
        self.name = name

class DogWithBreed(AnimalWithSuper):
    def __init__(self, name, breed):
        super().__init__(name)  # Call parent's __init__
        self.breed = breed

# --- 84. USING `super()` TO EXTEND METHODS ---
# Calling `super().method_name()` inside an overridden method keeps the parent
# behavior and adds extra child-specific behavior.
# Without `super()`, a child method completely replaces the parent's method.

class SoundAnimal:
    def make_sound(self):
        print("Generic animal sound")

class SoundDog(SoundAnimal):
    def make_sound(self):
        super().make_sound()  # Call parent's method
        print("Woof!")        # Add child-specific behavior

sound_dog = SoundDog()
sound_dog.make_sound()
# Output:
# Generic animal sound
# Woof!

# ====================================
# 📅 DAY 45 - 23 November 2026
# ====================================

# --- 85. METHOD OVERRIDING ---
# Method overriding lets a child class provide its own implementation
# of a method that already exists in the parent class.
# The child's version replaces that method for child instances,
# while other inherited methods remain unchanged unless overridden too.

class BaseAnimal:
    def __init__(self, name):
        self.name = name

    def make_sound(self):
        print("Some generic animal sound")

    def info(self):
        print(f"I am {self.name}")

class OverridingDog(BaseAnimal):
    def make_sound(self):
        print("Woof! Woof!")  # Overrides BaseAnimal.make_sound()

class OverridingCat(BaseAnimal):
    def make_sound(self):
        print("Meow!")

    def info(self):
        print(f"I am {self.name}, a sneaky cat")

# --- 86. USING `super()` IN CONSTRUCTORS & METHODS ---
# `super()` lets a child class call a parent's constructor or method
# so it can extend behavior instead of completely replacing it.
# Without `super()`, defining the same method in the child replaces the parent's version.

class ParentPet:
    def __init__(self, name):
        self.name = name

    def make_sound(self):
        print("Generic pet sound")

class ChildPuppy(ParentPet):
    def __init__(self, name, breed):
        super().__init__(name)  # Calls ParentPet.__init__
        self.breed = breed

    def make_sound(self):
        super().make_sound()    # Calls ParentPet.make_sound first
        print("Woof!")          # Adds child-specific behavior

# --- 87. MULTIPLE INHERITANCE & MRO (`__mro__`) ---
# Multiple inheritance lets a child class inherit from more than one parent
# using `class Child(Parent1, Parent2):`.
# Check `Child.__mro__` (Method Resolution Order) to see the order Python
# searches parent classes when looking up attributes or methods.

class LivingAnimal:
    def __init__(self, name):
        self.name = name

    def eat(self):
        return f"{self.name} is eating"

class Flyable:
    def fly(self):
        return f"{self.name} is flying"

class Bird(LivingAnimal, Flyable):
    def __init__(self, name, species):
        super().__init__(name)  # Calls LivingAnimal.__init__
        self.species = species

    def sing(self):
        return f"{self.name} is singing"

sparrow = Bird("Sparrow", "House sparrow")
print(sparrow.eat())   # From LivingAnimal
print(sparrow.fly())   # From Flyable
print(sparrow.sing())  # From Bird
print(Bird.__mro__)    # Shows Method Resolution Order

# ====================================
# 📅 DAY 46 - 24 November 2026
# ====================================

# --- 88. POLYMORPHISM ---
# Polymorphism ("many forms") allows objects of different classes
# to respond differently to the exact same method call through method overriding.
# It lets you treat different objects the same way through a common interface,
# making code more flexible and easier to extend.

class PolyAnimal:
    def speak(self):
        return "Animal makes a sound"

class PolyDog(PolyAnimal):
    def speak(self):
        return "Woof!"

class PolyCat(PolyAnimal):
    def speak(self):
        return "Meow!"

# --- 89. POLYMORPHISM WITH LOOPS & FUNCTIONS ---
# Because all these classes share the same `.speak()` interface,
# you can loop over mixed objects or pass them into a single function
# without checking what class each object belongs to.

animals = [PolyDog(), PolyCat(), PolyAnimal()]
for animal in animals:
    print(animal.speak())  # Each prints its own overridden version

def make_animal_speak(animal):
    print(animal.speak())

make_animal_speak(PolyDog())  # Woof!
make_animal_speak(PolyCat())  # Meow!

# ====================================
# 📅 DAY 47 - 25 November 2026
# ====================================

# --- 90. DUCK TYPING ---
# Duck typing focuses on what an object CAN DO (its methods/behavior),
# not what class it belongs to. It enables polymorphism without requiring
# inheritance from a shared parent class.
# If an object has the methods your function calls, it works—even if
# unrelated classes implement those methods in their own way.

class Duck:
    def swim(self):
        return "Duck swimming"

    def quack(self):
        return "Quack!"

class Person:
    def swim(self):
        return "Person swimming"

    def quack(self):
        return "Person imitating a duck: Quack!"

def make_it_swim_and_quack(duck_like_object):
    print(duck_like_object.swim())
    print(duck_like_object.quack())

# Works with any object that has swim() and quack()
make_it_swim_and_quack(Duck())
make_it_swim_and_quack(Person())

# --- 91. ABSTRACT BASE CLASSES (`ABC` & `@abstractmethod`) ---
# An abstract class acts as a blueprint/template that subclasses must follow.
# Import `ABC` and `abstractmethod` from the `abc` module.
# - `@abstractmethod` marks methods that subclasses MUST implement.
# - Subclasses that leave an `@abstractmethod` unimplemented stay abstract too.
# - Concrete (regular) methods on the abstract class can still have full code
#   that subclasses inherit directly.
# - You CANNOT instantiate an abstract class directly (raises TypeError).

from abc import ABC, abstractmethod

class Shape(ABC):
    @abstractmethod
    def area(self):
        pass

    @abstractmethod
    def perimeter(self):
        pass

    def describe(self):
        return "This is a shape"  # Concrete method (has implementation)

class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return 3.14 * self.radius ** 2

    def perimeter(self):
        return 2 * 3.14 * self.radius

# shape = Shape()  # TypeError: Can't instantiate abstract class

circle = Circle(5)
print(circle.area())      # 78.5
print(circle.describe())  # Inherited concrete method

# ====================================
# 📅 DAY 48 - 26 November 2026
# ====================================

# --- 92. INFORMATION HIDING & CONTROLLED ACCESS ---
# Information hiding restricts direct access to an object's internal data
# and exposes controlled access through public methods (getters/setters/actions).
# Python uses naming conventions (underscores) for three access control levels:
#   - `public` (no prefix): Accessible anywhere (inside, subclasses, outside).
#   - `_protected` (single underscore): Intended for internal use within the class
#     and its subclasses. Still works outside, though discouraged by convention.
#   - `__private` (double underscore): Intended for class-only access. Python
#     applies "name mangling" (`_ClassName__member`) to prevent accidental access
#     from outside or subclasses.

class BankAccountControlled:
    def __init__(self, owner, initial_balance):
        self.owner = owner                      # Public attribute
        self._balance = initial_balance         # Protected attribute
        self.__account_number = "ACC123456"     # Private attribute

    def get_balance(self):
        return self._balance

    def deposit(self, amount):
        if amount > 0:
            self._balance += amount
            return True
        return False

# Private attributes are name-mangled (`_ClassName__attr`), so direct
# `account.__account_number` raises an AttributeError, though Python still allows:
# print(account._BankAccountControlled__account_number)  # Violates information hiding

# --- 93. ACCESS LEVELS IN ACTION & SUBCLASSES ---
# - Public (`self.name`): Read/called freely anywhere.
# - Protected (`self._salary` / `self._balance`): Accessible inside the class
#   and inside subclasses (e.g., `SavingsAccount(BankAccount)`), discouraged outside.
# - Private (`self.__password` / `self.__account_id`): Only accessible directly
#   inside the defining class (`BankAccount` or `User`), NOT directly in subclasses.

class BankAccount:
    def __init__(self, owner, balance, account_id):
        self.owner = owner                  # Public
        self._balance = balance             # Protected
        self.__account_id = account_id      # Private

    def deposit(self, amount):              # Public method
        self._balance += amount

    def _calculate_interest(self):          # Protected method
        return self._balance * 0.02

    def __validate_transaction(self, amount):  # Private method
        return amount > 0 and amount <= self._balance

class SavingsAccount(BankAccount):
    def show_balance(self):
        return self._balance                # Protected - works in subclass

    def show_id(self):
        # return self.__account_id          # Private - AttributeError in subclass
        return "Cannot access private member"

account = BankAccount("Alice", 1000, "12345")
print(account.owner)                        # Public access -> Works fine
print(account._balance)                     # Protected access -> Works, not recommended
print(account._BankAccount__account_id)     # Name-mangled access -> 12345


# ====================================
# 📅 DAY 49 - 27 November 2026
# ====================================

# --- 94. MAGIC / DUNDER METHODS (`__init__`, `__str__`, `__len__`) ---
# Magic methods ("dunder" = double underscore) are special built-in methods
# that Python calls automatically in response to certain operations or
# built-in functions—you don't normally call them directly by name.
# Common ones:
#   - `__init__`: Runs automatically when creating a new object to set up attributes.
#   - `__str__`: Runs automatically when converting an object to a string via
#     `str(obj)` or `print(obj)`. Without `__str__`, `print(obj)` shows a
#     raw memory address instead of readable text.
#   - `__len__`: Runs automatically when calling `len(obj)` on an object.

class MagicBook:
    def __init__(self, title, author, pages):
        self.title = title
        self.author = author
        self.pages = pages

    def __str__(self):
        return f"{self.title} by {self.author}"

    def __len__(self):
        return self.pages

my_book = MagicBook("Python Programming", "John Smith", 350)
print(my_book)       # Calls __str__ automatically -> Python Programming by John Smith
print(len(my_book))  # Calls __len__ automatically -> 350

# ====================================
# 📅 DAY 50 - 28 November 2026
# ====================================

# --- 95. OPERATOR OVERLOADING ---
# Operator overloading lets your custom classes work with Python's built-in
# operators (`+`, `-`, `*`, `==`) by defining special dunder methods.
# Common operator overloading magic methods:
#   - `__add__(self, other)`  -> `+` operator (e.g., `v1 + v2`)
#   - `__sub__(self, other)`  -> `-` operator (e.g., `v1 - v2`)
#   - `__mul__(self, scalar)` -> `*` operator (e.g., `v1 * 3`)
#   - `__eq__(self, other)`   -> `==` operator (e.g., `v1 == v2`)
#   - `__str__(self)`         -> readable string representation

class Vector:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __add__(self, other):
        return Vector(self.x + other.x, self.y + other.y)

    def __mul__(self, scalar):
        return Vector(self.x * scalar, self.y * scalar)

    def __eq__(self, other):
        return self.x == other.x and self.y == other.y

    def __str__(self):
        return f"Vector({self.x}, {self.y})"

v1 = Vector(2, 3)
v2 = Vector(5, 7)
result = v1 + v2        # Calls v1.__add__(v2) -> Vector(7, 10)
scaled = v1 * 3         # Calls v1.__mul__(3)  -> Vector(6, 9)
print(v1 == v2)         # Calls v1.__eq__(v2)  -> False

# --- 96. CONTAINER MAGIC METHODS (`CustomList`) ---
# Container magic methods allow custom classes to behave like built-in
# containers (lists, dictionaries, etc.)—supporting `len()`, indexing (`[]`),
# loops (`for`), and membership checks (`in`).
# Key container magic methods:
#   - `__len__(self)`               -> enables `len(obj)`
#   - `__getitem__(self, index)`    -> enables retrieval via `obj[index]`
#   - `__setitem__(self, index, val)` -> enables assignment via `obj[index] = val`
#   - `__iter__(self)`              -> enables iteration via `for item in obj:`
#   - `__contains__(self, item)`    -> enables membership check via `item in obj`
# Common helper methods often added alongside them:
#   - `append(self, item)`, `pop(self, index=-1)`, `clear(self)`

class CustomList:
    def __init__(self, items=None):
        self.items = list(items) if items is not None else []

    def __len__(self):
        return len(self.items)

    def __getitem__(self, index):
        return self.items[index]

    def __setitem__(self, index, value):
        self.items[index] = value

    def __iter__(self):
        return iter(self.items)

    def __contains__(self, item):
        return item in self.items

    def append(self, item):
        self.items.append(item)

    def pop(self, index=-1):
        return self.items.pop(index)

    def clear(self):
        self.items.clear()

my_list = CustomList([1, 2, 3, 4])
print(len(my_list))     # 4  -> calls __len__
print(my_list[2])       # 3  -> calls __getitem__
my_list[1] = 10         #    -> calls __setitem__
print(3 in my_list)     # True -> calls __contains__
for item in my_list:    #    -> calls __iter__
    print(item)

# ====================================
# 📅 DAY 51 - 29 November 2026
# ====================================

# --- 97. INHERITANCE VS. COMPOSITION ---
# Object-oriented programming offers two main ways to reuse code:
#   - Inheritance ("is-a" relationship): A child class inherits attributes
#     and methods from a parent class. Creates tighter coupling between parent
#     and child, changes to the parent affect all children, and works best
#     for true hierarchical relationships.
#   - Composition ("has-a" relationship): A class holds an instance of another
#     class as an attribute and delegates work to it. Creates looser coupling,
#     allows behavior to change at runtime, and is easier to test and modify
#     (often favored for flexibility in most cases).

# Inheritance example ("is-a"):
class Animal:
    def __init__(self, name):
        self.name = name

    def eat(self):
        return f"{self.name} is eating"

class Dog(Animal):  # Dog "is an" Animal
    def bark(self):
        return "Woof!"

dog = Dog("Buddy")
print(dog.eat())   # Inherited method
print(dog.bark())  # Own method

# Composition example ("has-a"):
class Engine:
    def start(self):
        return "Engine started"

class Car:  # Car "has an" Engine
    def __init__(self):
        self.engine = Engine()  # Composition

    def start(self):
        return self.engine.start()

car = Car()
print(car.start())  # Uses composed engine

# --- 98. MIXINS ---
# Mixins are a special kind of multiple inheritance used to "mix in"
# additional functionality to classes without being standalone/complete
# classes themselves.
# Key characteristics of mixins:
#   - Not meant to be instantiated on their own
#   - Provide specific, reusable functionality
#   - Don't usually have `__init__` methods
#   - Names often end with "Mixin" or "able"
#   - Can be combined with multiple inheritance

import json

class JSONSerializableMixin:
    def to_json(self):
        return json.dumps(self.__dict__)

class PrintableMixin:
    def pretty_print(self):
        for key, value in self.__dict__.items():
            print(f"{key}: {value}")

class ComparableMixin:
    def __eq__(self, other):
        return self.__dict__ == other.__dict__

class User(JSONSerializableMixin):
    def __init__(self, name, email):
        self.name = name
        self.email = email

class Product(JSONSerializableMixin, PrintableMixin, ComparableMixin):
    def __init__(self, name, price):
        self.name = name
        self.price = price

# ====================================
# 📅 DAY 52 - 30 November 2026
# ====================================

# --- 99. INSTANCE, STATIC & CLASS METHODS ---
# Classes can have three types of methods, each differing in what they
# receive automatically and what data they are meant to work with:
#   - Instance methods (default): Receive `self` (the instance). Used to read
#     or modify data specific to an individual object.
#   - Static methods (`@staticmethod`): Receive neither `self` nor `cls`.
#     Act like regular helper/utility functions grouped inside a class
#     because they logically belong to its namespace.
#   - Class methods (`@classmethod`): Receive `cls` (the class itself).
#     Used to access or update class-level attributes and build alternative
#     constructors (factory methods).
#
# Both `@classmethod` and `@staticmethod` can be called on the class itself
# (`ClassName.method()`) or on an instance (`obj.method()`).

class MathHelper:
    @staticmethod
    def add(a, b):
        return a + b

result = MathHelper.add(5, 3)  # 8 -> called directly on the class

# --- 100. CLASS METHODS & ALTERNATIVE CONSTRUCTORS ---
# Using `cls(...)` inside a `@classmethod` creates and returns a new instance
# of `cls` without hardcoding the class name. If a subclass inherits the
# method, `cls` points to that subclass automatically.

class Person:
    count = 0

    def __init__(self, name):
        self.name = name
        Person.count += 1

    @classmethod
    def get_count(cls):
        return cls.count

    @classmethod
    def create_anonymous(cls):
        return cls("Anonymous")

print(Person.get_count())           # 0
anonymous = Person.create_anonymous()
print(anonymous.name)               # "Anonymous"
print(Person.get_count())           # 1

# ====================================
# 📅 DAY 53 - 01 December 2026
# ====================================

# --- 101. CONTEXT MANAGERS (`with`, `__enter__`, `__exit__`) ---
# Context managers allocate and release resources when needed so cleanup runs
# automatically—even if an error occurs inside the block.
# Using `with` ensures resources (like files) close cleanly without manual `.close()` calls.

with open("example.txt", "w") as file:
    file.write("Hello, world!")
# File is automatically closed here

# --- 102. CUSTOM CONTEXT MANAGERS (`__enter__` & `__exit__`) ---
# Build a custom context manager by defining `__enter__` and `__exit__`:
# - `__enter__(self)`: Runs when entering `with`; sets up resources and returns
#   the object/resource bound to `as ...` (often `self`).
# - `__exit__(self, exc_type, exc_val, exc_tb)`: Runs on exit for cleanup.
#   - `exc_type`: Exception type, or `None` if no error occurred
#   - `exc_val`: Exception instance/value, or `None`
#   - `exc_tb`: Traceback object, or `None`
#   - Returning `False` lets exceptions propagate; returning truthy suppresses them.

class MyContext:
    def __enter__(self):
        print("Entering the context")
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        print("Exiting the context")
        return False  # Don't suppress exceptions

with MyContext() as ctx:
    print("Inside the context")

# --- 103. HANDLING EXCEPTIONS IN CONTEXT MANAGERS ---
# Inspect `exc_type` and `exc_val` inside `__exit__` to log or handle errors
# while still performing cleanup.

class SafeContext:
    def __enter__(self):
        print("Setting up resources")
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        print("Cleaning up resources")
        if exc_type:
            print(f"An exception occurred: {exc_val}")
        return False  # Don't suppress the exception

# ====================================
# 📅 DAY 54 - 02 December 2026
# ====================================

# --- 104. `*args` (VARIABLE POSITIONAL ARGUMENTS) ---
# `*args` collects any extra positional arguments passed to a function or method into a tuple.
# The name `args` is a convention; the single `*` does the unpacking/packing.

class Calculator:
    def add_numbers(self, *args):
        return sum(args)

calc = Calculator()
print(calc.add_numbers(1, 2, 3))                # 6
print(calc.add_numbers(10, 20, 30, 40, 50))    # 150

# Using *args in __init__:
class Team:
    def __init__(self, team_name, *players):
        self.team_name = team_name
        self.players = list(players)

team = Team("Warriors", "Alice", "Bob", "Charlie")
print(team.players)  # ['Alice', 'Bob', 'Charlie']

# Unpacking a list/iterable into positional arguments with *:
numbers = [1, 2, 3, 4, 5]
print(calc.add_numbers(*numbers))  # 15

# --- 105. `**kwargs` (VARIABLE KEYWORD ARGUMENTS) ---
# `**kwargs` collects any extra keyword arguments (key=value) into a dictionary.

class Person:
    def __init__(self, name, **kwargs):
        self.name = name
        self.details = kwargs

    def show_info(self):
        print(f"Name: {self.name}")
        for key, value in self.details.items():
            print(f"{key}: {value}")

person = Person("Alice", age=25, city="New York", job="Engineer")
person.show_info()

# Unpacking a dictionary into keyword arguments with **:
def make_profile(name, age=18, city="Unknown"):
    return f"{name}, {age}, {city}"

profile_data = {"age": 25, "city": "Johannesburg"}
print(make_profile("Alice", **profile_data))  # Alice, 25, Johannesburg

# --- 106. COMBINING PARAMETERS, `*args` & `**kwargs` ---
# Order in a function/method signature must be:
# regular parameters -> *args -> **kwargs

class Logger:
    def log(self, level, *messages, **options):
        timestamp = options.get("timestamp", False)
        color = options.get("color", "default")

        if timestamp:
            print("[2026-12-02 22:23:29]", end=" ")
        print(f"[{level}]", end=" ")
        for message in messages:
            print(message, end=" ")
        print(f"(color={color})")

logger = Logger()
logger.log("INFO", "User", "logged", "in", timestamp=True, color="green")

# ====================================
# 📅 DAY 55 - 03 December 2026
# ====================================

# --- 107. DESIGN PATTERNS OVERVIEW & CATEGORIES ---
# Design patterns are reusable solutions to common software design problems.
# Benefits:
#   - Reusability: Apply proven solutions to similar problems
#   - Communication: Shared vocabulary among developers
#   - Best Practices: Time-tested solutions
#   - Maintainability: Well-structured, organized code
#
# Main categories:
#   - Creational: How objects are created (e.g., Singleton, Factory)
#   - Structural: How objects are composed (e.g., Adapter, Decorator)
#   - Behavioral: How objects interact (e.g., Observer, Strategy, Command)

# --- 108. SINGLETON PATTERN (`__new__`) ---
# Ensures a class has only one instance and provides a global point of access.
# `__new__` controls object creation before `__init__` runs on a new instance.

class Singleton:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

singleton1 = Singleton()
singleton2 = Singleton()
print(singleton1 is singleton2)  # True - same object instance

class DatabaseConnection:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance.connection = "Connected to database"
        return cls._instance

    def query(self, sql):
        return f"Executing: {sql}"

class Config:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance.settings = {}
        return cls._instance

    def set_setting(self, key, value):
        self.settings[key] = value

    def get_setting(self, key):
        return self.settings.get(key)

# --- 109. FACTORY PATTERN ---
# Creates objects without exposing the exact class instantiation logic to callers.
# Using `*args` lets a factory pass different constructor arguments per type.

class VehicleFactory:
    def create_vehicle(self, vehicle_type, brand):
        if vehicle_type == "car":
            return Car(brand)
        elif vehicle_type == "bike":
            return Bike(brand)
        else:
            raise ValueError(f"Unknown type: {vehicle_type}")

class FlexibleFactory:
    def create_vehicle(self, vehicle_type, *args):
        if vehicle_type == "car":
            return Car(args[0])
        elif vehicle_type == "truck":
            return Truck(args[0], args[1])
        else:
            raise ValueError(f"Unknown type: {vehicle_type}")

# ====================================
# 📅 DAY 56 - 04 December 2026
# ====================================

# --- 110. OBSERVER PATTERN ---
# Defines a one-to-many relationship where one object (subject) notifies multiple
# dependent objects (observers) automatically when its state changes.
# Subject manages observers (add_observer, notify -> calls observer.update(...)).

class Subject:
    def __init__(self):
        self._observers = []

    def add_observer(self, observer):
        self._observers.append(observer)

    def notify(self, message):
        for observer in self._observers:
            observer.update(message)

class EmailNotifier:
    def update(self, message):
        print(f"Email sent: {message}")

class SMSNotifier:
    def update(self, message):
        print(f"SMS sent: {message}")

# Stock price tracker example:
class Stock:
    def __init__(self, symbol, price):
        self.symbol = symbol
        self._price = price
        self._observers = []

    def add_observer(self, observer):
        self._observers.append(observer)

    def set_price(self, price):
        self._price = price
        self.notify()

    def notify(self):
        for observer in self._observers:
            observer.update(self.symbol, self._price)

class Investor:
    def __init__(self, name):
        self.name = name

    def update(self, symbol, price):
        print(f"{self.name} notified: {symbol} is now ${price}")

# --- 111. STRATEGY PATTERN ---
# Defines a family of algorithms, encapsulates each one, and makes them interchangeable
# so you can switch behavior at runtime without changing client code.
# A context class holds a strategy and delegates work through a common method (e.g., pay or sort).

class CreditCard:
    def pay(self, amount):
        return f"Paid ${amount} with Credit Card"

class PayPal:
    def pay(self, amount):
        return f"Paid ${amount} with PayPal"

class Bitcoin:
    def pay(self, amount):
        return f"Paid ${amount} with Bitcoin"

class ShoppingCart:
    def __init__(self):
        self.total = 0
        self.payment_strategy = None

    def add_item(self, price):
        self.total += price

    def set_payment_strategy(self, strategy):
        self.payment_strategy = strategy

    def checkout(self):
        return self.payment_strategy.pay(self.total)

# Sorting strategy example:
class BubbleSort:
    def sort(self, data):
        return f"Bubble sorted: {sorted(data)}"

class QuickSort:
    def sort(self, data):
        return f"Quick sorted: {sorted(data)}"

class Sorter:
    def __init__(self, strategy):
        self.strategy = strategy

    def set_strategy(self, strategy):
        self.strategy = strategy

    def sort_data(self, data):
        return self.strategy.sort(data)

# ====================================
# 📅 DAY 57 - 05 December 2026
# ====================================

# --- 112. COMMAND PATTERN ---
# Encapsulates a request/action as an object so you can parameterize, queue,
# log operations, or support undo functionality.
# Key roles:
#   - Command (e.g., Command / UndoableCommand): defines `execute()` (and `undo()`)
#   - Concrete Command (e.g., LightOnCommand, LightOffCommand): wraps a receiver and calls its method
#   - Receiver (e.g., Light): performs the actual work (`turn_on()`, `turn_off()`)
#   - Invoker (e.g., RemoteControl / SmartRemote): triggers commands (and tracks `last_command` for undo)

class Command:
    def execute(self):
        pass

class UndoableCommand(Command):
    def undo(self):
        pass

class Light:
    def turn_on(self):
        print("Light is on")

    def turn_off(self):
        print("Light is off")

class LightOnCommand(UndoableCommand):
    def __init__(self, light):
        self.light = light

    def execute(self):
        self.light.turn_on()

    def undo(self):
        self.light.turn_off()

class LightOffCommand(UndoableCommand):
    def __init__(self, light):
        self.light = light

    def execute(self):
        self.light.turn_off()

    def undo(self):
        self.light.turn_on()

class RemoteControl:
    def __init__(self):
        self.command = None

    def set_command(self, command):
        self.command = command

    def press_button(self):
        self.command.execute()

class SmartRemote:
    def __init__(self):
        self.last_command = None

    def execute_command(self, command):
        command.execute()
        self.last_command = command

    def undo(self):
        if self.last_command:
            self.last_command.undo()

# --- 113. ADAPTER PATTERN ---
# Allows objects with incompatible interfaces to work together by wrapping an
# existing class with a new interface that client code expects, without modifying
# the original class.

class OldPrinter:
    def old_print(self, text):
        return f"OLD: {text}"

class NewPrinter:
    def print(self, text):
        return f"NEW: {text}"

class PrinterAdapter:
    def __init__(self, old_printer):
        self.old_printer = old_printer

    def print(self, text):
        return self.old_printer.old_print(text)

def print_document(printer, text):
    return printer.print(text)

class MediaAdapter:
    def __init__(self, player, audio_type):
        self.player = player
        self.audio_type = audio_type

    def play(self, filename):
        if self.audio_type == "mp3":
            return self.player.play_mp3(filename)
        elif self.audio_type == "mp4":
            return self.player.play_mp4(filename)

# --- 114. DECORATOR PATTERN (STRUCTURAL) ---
# Adds new functionality to an object dynamically by wrapping it in decorator
# objects that share the same interface, avoiding subclass explosion.

class Text:
    def __init__(self, content):
        self.content = content

    def render(self):
        return self.content

class BoldDecorator:
    def __init__(self, text):
        self.text = text

    def render(self):
        return f"<b>{self.text.render()}</b>"

class ItalicDecorator:
    def __init__(self, text):
        self.text = text

    def render(self):
        return f"<i>{self.text.render()}</i>"

class Coffee:
    def cost(self):
        return 5

    def description(self):
        return "Simple coffee"

class MilkDecorator:
    def __init__(self, coffee):
        self.coffee = coffee

    def cost(self):
        return self.coffee.cost() + 2

    def description(self):
        return self.coffee.description() + " + Milk"

class SugarDecorator:
    def __init__(self, coffee):
        self.coffee = coffee

    def cost(self):
        return self.coffee.cost() + 1

    def description(self):
        return self.coffee.description() + " + Sugar"

# --- 115. TEMPLATE METHOD PATTERN ---
# Defines the skeleton/steps of an algorithm in a base class method (`process()`),
# letting subclasses override specific steps without changing the overall flow.

class DataProcessor:
    def process(self):
        self.read_data()
        self.process_data()
        self.save_data()

    def read_data(self):
        print("Reading data...")

    def process_data(self):
        raise NotImplementedError("Subclasses must implement process_data")

    def save_data(self):
        print("Saving data...")

class CSVProcessor(DataProcessor):
    def process_data(self):
        print("Processing CSV data")

class JSONProcessor(DataProcessor):
    def process_data(self):
        print("Processing JSON data")

# ====================================
# 📅 DAY 58 - 06 December 2026
# ====================================

# --- 116. DECORATOR PATTERN (WRAPPING OBJECTS) ---
# Adds functionality to an object dynamically without changing its class structure
# by wrapping it inside decorator objects that share the same interface.

class Coffee:
    def cost(self):
        return 5

    def description(self):
        return "Simple coffee"

class MilkDecorator:
    def __init__(self, coffee):
        self.coffee = coffee

    def cost(self):
        return self.coffee.cost() + 2

    def description(self):
        return self.coffee.description() + " + Milk"

class SugarDecorator:
    def __init__(self, coffee):
        self.coffee = coffee

    def cost(self):
        return self.coffee.cost() + 1

    def description(self):
        return self.coffee.description() + " + Sugar"

my_coffee = Coffee()
my_coffee = MilkDecorator(my_coffee)
my_coffee = SugarDecorator(my_coffee)
# my_coffee.cost() -> 8, my_coffee.description() -> "Simple coffee + Milk + Sugar"

class Text:
    def __init__(self, content):
        self.content = content

    def render(self):
        return self.content

class BoldDecorator:
    def __init__(self, text):
        self.text = text

    def render(self):
        return f"<b>{self.text.render()}</b>"

class ItalicDecorator:
    def __init__(self, text):
        self.text = text

    def render(self):
        return f"<i>{self.text.render()}</i>"

message = Text("Hello World")
message = BoldDecorator(message)
message = ItalicDecorator(message)
# message.render() -> "<i><b>Hello World</b></i>"

# --- 117. TEMPLATE METHOD PATTERN ---
# Defines the skeleton/steps of an algorithm in a parent class method (`process()`),
# letting subclasses override specific steps without altering the overall flow.

class DataProcessor:
    def process(self):
        self.read_data()
        self.process_data()
        self.save_data()

    def read_data(self):
        print("Reading data...")

    def process_data(self):
        raise NotImplementedError("Subclasses must implement this")

    def save_data(self):
        print("Saving data...")

class CSVProcessor(DataProcessor):
    def process_data(self):
        print("Processing CSV data")

class JSONProcessor(DataProcessor):
    def process_data(self):
        print("Processing JSON data")

# --- 118. STATE PATTERN ---
# Encapsulates state-specific behavior in separate state classes and lets a
# context object delegate work to its current state, avoiding big if/else chains.

class RedState:
    def next_state(self, light):
        print("Red -> Green")
        light.state = GreenState()

    def current_color(self):
        return "Red"

class GreenState:
    def next_state(self, light):
        print("Green -> Yellow")
        light.state = YellowState()

    def current_color(self):
        return "Green"

class TrafficLight:
    def __init__(self):
        self.state = RedState()

    def change(self):
        self.state.next_state(self)

    def get_color(self):
        return self.state.current_color()

# --- 119. COMPOSITE PATTERN ---
# Treats individual objects (leaf) and collections of objects (composite)
# uniformly through a shared interface, ideal for tree structures like menus or folders.

class MenuItem:
    def __init__(self, name, price):
        self.name = name
        self.price = price

    def get_price(self):
        return self.price

    def show(self):
        return f"{self.name}: ${self.price}"

class Menu:
    def __init__(self, name):
        self.name = name
        self.items = []

    def add(self, item):
        self.items.append(item)

    def get_price(self):
        total = 0
        for item in self.items:
            total += item.get_price()
        return total

    def show(self):
        result = f"{self.name} Menu:"
        for item in self.items:
            result += f"\n  {item.show()}"
        return result

# --- 120. OOP PRACTICE: `next()` & GUARD ORDERING ---
# Use `next((generator...), default)` to find the first matching object in a list
# or return `None` when nothing matches. In multi-step operations (like borrowing
# a book), check validation conditions in a clear, intentional order.

# Example lookup pattern:
# found = next((b for b in self.books if b.isbn == book_isbn), None)
