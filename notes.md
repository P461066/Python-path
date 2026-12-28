# Python Notes — My Learning Journey

> **Started:** 08 September 2026
>
> **Format:** Obsidian / GitHub Markdown with standalone topic headings and syntax-highlighted Python code blocks.

---

# DAY 1 - 08 September 2026: Variables, Strings & Booleans

## 1. Variables

A variable is a container that stores data. Python automatically detects the data type.

```python
age = 20
score = 2100
```

> **Tip:** Variable names cannot contain spaces. Use `snake_case` instead.
>
> * `my score = 100` ❌ invalid
> * `my_score = 1000` ✅ valid

## 2. String (`str`)

A string stores text. Use single quotes or double quotes around text.

```python
text1 = 'This is a sentence'
text2 = "This is also a sentence"
```

## 3. Boolean (`bool`)

A boolean only has two values: `True` or `False`.

```python
variable_true = True
variable_false = False
```

> **Tip:** Python is case-sensitive.
>
> * `true` ❌ wrong
> * `True` ✅ correct

---

# DAY 2 - 09 September 2026: Arithmetic, Augmented Assignment, Modulus & Comparison Operators

## 4. Arithmetic Operators

* `+` addition
* `-` subtraction
* `*` multiplication
* `/` division
* `%` modulus (remainder)
* `**` exponent

```python
a = 2
b = 3
c = a + b
print(c)  # 5
```

## 5. Augmented Assignment

Instead of writing `a = a + 3`, we can write `a += 3`.

```python
x = 10
x += 3    # x = 13
x -= 2    # x = 11
x *= 4    # x = 44
x /= 2    # x = 22.0
x %= 5    # x = 2.0
```

## 6. Modulus Operator (`%`)

`%` returns the remainder of division.

```python
remainder = 10 % 3  # 10 / 3 = 3 remainder 1

# Common use:
# number % 2 == 0 -> even number
# number % 2 != 0 -> odd number
```

## 7. Comparison Operators

They compare two values and return `True` or `False`:

* `==` equal to
* `!=` not equal to
* `>` greater than
* `<` less than
* `>=` greater than or equal to
* `<=` less than or equal to

```python
print(1 == 2)  # False
print(1 == 1)  # True
print(1 != 2)  # True
print(1 > 2)   # False
print(1 < 2)   # True
print(1 >= 2)  # False
print(1 <= 2)  # True
```

---

# DAY 3 - 10 September 2026: Logical Operators & De Morgan's Laws

## 8. Logical Operators

* `and` -> `True` if both are `True`
* `or`  -> `True` if at least one is `True`
* `not` -> reverses the result

```python
result1 = (13 > 12 and 12 < 13)   # True
result2 = (13 > 12 or 13 < 12)    # True
result3 = not (13 < 12)           # True
```

## 9. De Morgan's Laws

* `not (A and B) == (not A) or (not B)`
* `not (A or B)  == (not A) and (not B)`

```python
# Example 1:
number = 15
result = not (number >= 1 and number <= 10)
# Same as: number < 1 or number > 10
print(result)  # True

# Example 2:
is_student = False
is_employed = False
result2 = not (is_student or is_employed)
print(result2)  # True
```

---

# DAY 4 - 11 September 2026: If / Elif / Else & Nested If Statements

## 10. If Statements

An `if` statement runs code only when a condition is `True`.

```python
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
```

## 11. Nested If Statements

You can put `if` statements inside other `if` statements.

```python
age = 20
has_license = True

if age > 18:
    if has_license:
        print("You can drive")
    else:
        print("Get a license first")
else:
    print("Too young to drive")
```

---

# DAY 5 - 12 September 2026: Input, Type Conversion & String vs. Numeric Addition

## 12. `input()`

`input()` gets text from the user. It **always** returns a string.

```python
name = input("Enter your name: ")
print("Hello " + name)
```

## 13. Type Conversion

* `int()`   -> integer
* `float()` -> decimal number
* `str()`   -> string
* `bool()`  -> boolean

```python
age = int(input("Enter your age: "))
price = float(input("Enter price: "))
```

## 14. Important Tip: String vs. Numeric Addition

* `"5" + "5" = "55"` (string concatenation)
* `5 + 5 = 10` (numeric addition)

So if you want to add numbers from user input, convert them first.

---

# DAY 6 - 13 September 2026: While Loops & For Loops

## 15. While Loop

A `while` loop runs while a condition is `True`.

```python
count = 1
while count <= 5:
    print(count)
    count += 1
```

## 16. For Loop

A `for` loop is used to repeat code over a sequence.

```python
for i in range(5):
    print(i)  # 0, 1, 2, 3, 4
```

---

# DAY 7 - 14 September 2026: Break & Continue

## 17. `break` and `continue`

* `continue` -> skip the current iteration
* `break` -> stop the loop completely

```python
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
```

---

# DAY 8 - 15 September 2026: `range()`

## 18. `range()`

* `range(stop)` -> starts at `0` and goes up to `stop - 1`
* `range(start, stop)` -> starts at `start` and goes to `stop - 1`
* `range(start, stop, step)` -> uses a custom step size

```python
for i in range(5):
    print(i)

for i in range(2, 6):
    print(i)

for i in range(1, 10, 2):
    print(i)

for i in range(10, 0, -2):
    print(i)
```

---

# DAY 9 - 16 September 2026: Nested Loops

## 19. Nested Loops

A nested loop is a loop inside another loop. The outer loop runs first; for each outer loop value, the inner loop runs completely.

```python
for x in range(2):
    for y in range(2):
        print(x, y)

# Output:
# 0 0
# 0 1
# 1 0
# 1 1
```

---

# DAY 10 - 17 September 2026: Functions

## 20. Functions (`def`)

A function is a reusable block of code that helps organize logic and avoid repetition (`Input -> process -> output`).

```python
# Example 1: simple function
def greet(name):
    print(f"Hello {name}")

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
```

**Important points:**

* `def` starts a function definition
* `function_name` should be descriptive
* Parameters are values passed into the function
* `return` sends a value back to the caller
* Call a function by writing its name followed by parentheses

---

# DAY 11 - 18 September 2026: Return Statement & `print()` vs. `return`

## 21. Return Statement (`return` vs. `print()`)

The `return` statement sends a value back to the caller and ends the function immediately. If no `return` is used, the function returns `None`.

* `print()` shows text on the screen, but you cannot use it later.
* `return` gives the value back so you can store it in a variable.

```python
def add_numbers(a, b):
    return a + b

print(add_numbers(2, 3))  # 5

def is_even(n):
    return n % 2 == 0

print(is_even(4))  # True
print(is_even(7))  # False

def with_print():
    print(10)

def with_return():
    return 10

x = with_print()   # x = None
y = with_return()  # y = 10
print(x)
print(y)
```

---

# DAY 12 - 19 September 2026: Default Parameters

## 22. Default Parameters

A default parameter is used when no argument is supplied. **Rule:** required parameters must come first; default parameters come after them.

```python
# Correct:
def greet_with_default(name, greeting="Hello"):
    return f"{greeting}, {name}!"

print(greet_with_default("Pablo"))                  # Hello, Pablo!
print(greet_with_default("Pablo", "Good morning"))  # Good morning, Pablo!

# Incorrect (SyntaxError):
# def greet(greeting="Hello", name):
#     return f"{greeting}, {name}!"

def introduce(name, age=18):
    return f"My name is {name} and I am {age} years old."

print(introduce("Pablo"))      # Uses default age: 18
print(introduce("Pablo", 20))  # Uses provided age: 20
```

---

# DAY 13 - 20 September 2026: List Basics

## 23. List Basics

A list stores multiple values in square brackets. Lists are ordered, changeable, and indexed from `0`.

```python
fruits = ["apple", "banana", "orange"]
numbers = [10, 20, 30, 40]
mixed = [1, "hello", True, 3.6]
empty_list = []

print(fruits)
print(len(numbers))  # 4
```

---

# DAY 14 - 21 September 2026: Accessing, Modifying, Looping Through & Measuring Lists

## 24. Accessing List Items

Indexing starts at `0`. Negative index `-1` accesses the last item (same as `letters[len(letters) - 1]`).

```python
letters = ["a", "b", "c", "d", "e"]
print(letters[0])   # a: first item
print(letters[2])   # c: third item
print(letters[-1])  # e: last item
```

## 25. Modifying List Items

```python
fruits = ["apple", "banana", "cherry"]
fruits[1] = "orange"
print(fruits)  # ['apple', 'orange', 'cherry']
```

## 26. Looping Through a List

```python
# Loop directly through values:
for fruit in fruits:
    print(fruit)

# Using range(len(list)) for index:
for index in range(len(fruits)):
    print(index, fruits[index])

# Using enumerate() for both index and value:
for index, fruit in enumerate(fruits):
    print(index, fruit)
```

## 27. List Length

```python
print(len(fruits))  # 3
```

---

# DAY 15 - 22 September 2026: List Methods, Copies & Aliases

## 28. Basic List Methods, Copies & Aliases

```python
# append(element): adds an element to the end
numbers = [1, 2, 3]
numbers.append(4)
print(numbers)  # [1, 2, 3, 4]

# clear(): removes all elements
numbers.clear()
print(numbers)  # []

# pop(index): removes and returns element at index (default last)
numbers = [10, 20, 30]
last_item = numbers.pop()
print(last_item)  # 30
print(numbers)    # [10, 20]

# reverse(): reverses order in place
letters = ["a", "b", "c"]
letters.reverse()
print(letters)  # ['c', 'b', 'a']

# sort(): sorts ascending in place
scores = [7, 3, 9, 1]
scores.sort()
print(scores)  # [1, 3, 7, 9]

# Cloning a list [:]
fruits = ["apple", "banana", "orange"]
fruits_copy = fruits[:]
fruits_copy.append("potatoes")
print(fruits_copy)  # ['apple', 'banana', 'orange', 'potatoes']

# Creating aliases (both point to the same list)
colors = ['red', 'orange', 'purple']
hues = colors
hues.append('blue')
print(hues)    # ['red', 'orange', 'purple', 'blue']
print(colors)  # ['red', 'orange', 'purple', 'blue']
```

---

# DAY 16 - 23 September 2026: Tuples

## 29. Tuples

A tuple is an immutable (read-only) data structure created with parentheses `()`.

```python
coordinates = (67, 678)
x = coordinates[0]  # 67
y = coordinates[1]  # 678

# LIST vs TUPLE
my_list = [1, 2, 3]     # Mutable (can change)
my_tuple = (1, 2, 3)    # Immutable (cannot change)

my_list[0] = 10   # Works
# my_tuple[0] = 10  # Error!
```

> **Tip:** Use a list when you need to change items; use a tuple when values should stay fixed.

---

# DAY 17 - 24 September 2026: `enumerate()`, String Methods & Iterating Through Strings

## 30. `enumerate()`

`enumerate()` loops through a sequence while tracking the index of each item.

```python
fruits = ["apple", "banana", "orange"]

for index, fruit in enumerate(fruits):
    print(f"Index {index}: {fruit}")
# Output:
# Index 0: apple
# Index 1: banana
# Index 2: orange
```

## 31. String Methods

```python
text = "HELLO"
print(text.lower())  # hello
```

## 32. Iterating Over Strings

```python
text = "Hello"

for character in text:
    print(character)

for index in range(len(text)):
    print(text[index])
```

---

# DAY 18 - 25 September 2026: `join()` & List Slicing

## 33. Joining a List into a String (`join()`)

`join()` combines list items into one string using the string before `.join()` as the separator.

```python
words = ["Hello", "World", "Python"]
text = " ".join(words)
print(text)  # Hello World Python

fruits = ["apple", "banana", "cherry"]
line = ",".join(fruits)
print(line)  # apple,banana,cherry
```

## 34. List Slicing

Syntax: `list[start:stop]` — `start` is inclusive, `stop` is exclusive.

```python
numbers = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
print(numbers[2:6])  # [2, 3, 4, 5]
print(numbers[:5])   # [0, 1, 2, 3, 4]
print(numbers[5:])   # [5, 6, 7, 8, 9]
```

---

# DAY 19 - 26 September 2026: List Operators & Slicing with Steps

## 35. List Manipulation Operators

`+` combines lists; `*` repeats a list.

```python
list1 = [1, 2, 3]
list2 = [4, 5, 6]
combined = list1 + list2
print(combined)  # [1, 2, 3, 4, 5, 6]

numbers = [1, 2]
repeated = numbers * 3
print(repeated)  # [1, 2, 1, 2, 1, 2]
```

## 36. Slicing with Step

Syntax: `list[start:stop:step]`. Negative step reverses order.

```python
numbers = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
print(numbers[1:8:2])  # [1, 3, 5, 7]
print(numbers[2:9:3])  # [2, 5, 8]
print(numbers[-3:])    # [7, 8, 9]
print(numbers[:-2])    # [0, 1, 2, 3, 4, 5, 6, 7]
print(numbers[::-1])   # [9, 8, 7, 6, 5, 4, 3, 2, 1, 0]
```

---

# DAY 20 - 27 September 2026: Membership Operators & List Operations Review

## 37. Membership Operators

* `element in list` -> `True` if present
* `element not in list` -> `True` if absent

```python
fruits = ["apple", "banana", "cherry"]
print("banana" in fruits)      # True
print("mango" in fruits)       # False
print("mango" not in fruits)   # True
print("banana" not in fruits)  # False
```

## 38. List Operations Review

```python
list1 = [1, 2, 3]
list2 = [4, 5, 6]
print(list1 + list2)  # [1, 2, 3, 4, 5, 6]
print([1, 2] * 3)     # [1, 2, 1, 2, 1, 2]
```

---

# DAY 21 - 03 October 2026: F-Strings & Formatting

## 39. F-Strings

F-strings cleanly embed variables/expressions inside curly braces `{}`.

```python
name = "Mpho"
age = 21
print(f"My name is {name} and I am {age} years old")
```

## 40. F-String Formatting Options

```python
# 1. Padding with zeros
score = 7
print(f"Zero-padded: {score:03}")  # 007

# 2. Controlling signs
pos, neg = 42, -21
print(f"Positive with sign: {pos:+}")  # +42
print(f"Negative with sign: {neg:+}")  # -21

# 3. Alignment (< left, > right, ^ center)
word = "Hello"
print(f"Left-aligned:   {word:-<11}")  # Hello------
print(f"Right-aligned:  {word:*>11}")  # ******Hello
print(f"Center-aligned: {word:~^11}")  # ~~~Hello~~~

# 4. Width specification
print(f"Width 10: |{word:10}|")  # |Hello     |

# 5. Grouping with separators
salary = 1234567
print(f"With commas:      ${salary:,}")  # $1,234,567
print(f"With underscores: {salary:_}")   # 1_234_567

# 6. Decimal places
pi = 3.14159265
print(f"Pi with 2 decimals: {pi:.2f}")  # 3.14
print(f"Pi with 4 decimals: {pi:.4f}")  # 3.1416
```

## 41. Key Points About F-Strings

Syntax: `f"{variable:format_spec}"`

* Alignment: `<`, `>`, `^`
* Fill character: any character before alignment
* Width: minimum field width
* Type: `d`, `f`, `b`, `x`, `%`, `e`

---

# DAY 22 - 22 October 2026: Dictionaries & Nested Dictionaries

## 42. Dictionaries & Nested Dictionaries

Dictionaries store unique key-value pairs inside `{}` and are mutable.

```python
student = {
    "name": "Pablo",
    "age": 20,
    "course": "Python"
}

print(student["name"])
student["city"] = "Lagos"
student.update({"country": "USA"})
print("name" in student)  # True
student["age"] = 21
student.pop("course")

for key in student:
    print(key)

for value in student.values():
    print(value)

for key, value in student.items():
    print(key, value)
```

## 43. Nested Dictionary Access

```python
students = {
    "Alice": {"age": 20, "grade": "A"},
    "Bob": {"age": 22, "grade": "B"}
}

print(students["Alice"]["age"])  # 20
students["Alice"]["major"] = "Math"
```

---

# DAY 23 - 12 October 2026: Constants & Multiple Assignment

## 44. Constants

By convention, constants use `UPPER_SNAKE_CASE` to signal they should not change.

```python
PI = 3.14159
HOURS_IN_A_DAY = 24
MAX_USERS = 100
```

## 45. Multiple Assignment

```python
a, b, c = 1, 2, 3
x = y = z = 10
first, second, third = [1, 2, 3]
```

---

# DAY 24 - 13 October 2026: Sets, List Comprehensions & Dictionary Review

## 46. Sets

A set stores unique, unordered values without duplicates.

```python
numbers = [1, 2, 2, 3, 4, 4, 5]
unique_numbers = set(numbers)
print(unique_numbers)  # {1, 2, 3, 4, 5}

set_a = {1, 2, 3, 4}
set_b = {3, 4, 5, 6}
print(set_a | set_b)  # union
print(set_a & set_b)  # intersection
print(set_a - set_b)  # difference
```

## 47. List Comprehensions

```python
squares = [n * n for n in range(1, 6)]
print(squares)  # [1, 4, 9, 16, 25]

evens = [n for n in range(1, 11) if n % 2 == 0]
print(evens)  # [2, 4, 6, 8, 10]
```

## 48. Looping Through a Dictionary

```python
my_dict = {'name': 'Alice', 'age': 30, 'city': 'New York'}

for key in my_dict:
    print(key)

for value in my_dict.values():
    print(value)

for key, value in my_dict.items():
    print(f'{key}: {value}')
```

## 49. Dictionary Review

```python
student = {"name": "Pablo", "age": 21, "course": "Python"}
print(student.get("name"))  # Pablo
print(student.keys())
print(student.values())
print(student.items())
```

## 50. Practice Exercises

* [ ] Create a set from a list with duplicate values.
* [ ] Use a list comprehension to make a list of squares from 1 to 10.
* [ ] Create a dictionary of your favorite foods and prices.
* [ ] Use `student.get()` to safely get a value that may not exist.

---

# DAY 25 - 14 October 2026: Placeholders, `round()` & `list()`

## 51. Placeholders (`_`)

Use `_` when a loop or unpacked variable is intentionally ignored.

```python
for _ in range(5):
    print("Looping")

data = (1, 2, 3, 4, 5)
first, _, _, _, last = data
print(first, last)  # 1 5
```

## 52. `round()` Function

Python uses banker's rounding (rounds halfway cases to the nearest even number).

```python
print(round(4.567))       # 5
print(round(4.567, 2))    # 4.57
print(round(456.78, -1))  # 460
print(round(2.5))         # 2
print(round(3.5))         # 4
```

## 53. `list()`

Converts an iterable into a new list (shallow copy) and consumes iterators like `map`/`filter`/`zip`.

```python
print(list((1, 2, 3)))         # [1, 2, 3]
print(list("hello"))           # ['h', 'e', 'l', 'l', 'o']
print(list(range(5)))          # [0, 1, 2, 3, 4]
print(list({3, 1, 2}))         # order may vary
print(list({'a': 1, 'b': 2}))  # ['a', 'b']

mapped = map(lambda x: x * 2, range(5))
print(list(mapped))            # [0, 2, 4, 6, 8]

z = zip([1, 2], ['a', 'b'])
print(list(z))                 # [(1, 'a'), (2, 'b')]
```

---

# DAY 26 - 25 October 2026: Ternary Operators & Practice Challenge

## 54. Ternary Operators

Syntax: `value_if_true if condition else value_if_false`

```python
age = 20
status = "Eligible" if age >= 18 else "Not Eligible"
print(status)  # Eligible

score = 75
print("Pass" if score >= 50 else "Fail")  # Pass
```

## 55. Practice Challenge: Score Status

```python
score = int(input("Enter your score: "))
status = "Pass" if score >= 50 else "Fail"
print(f"Status: {status}")
```

---

# DAY 27 - 26 October 2026: Indentation Errors

## 56. Indentation Errors

Python defines code block scope with indentation. Inconsistent indentation causes `IndentationError`.

```python
# Correct:
if x > 5:
    print("x is greater than 5")
else:
    print("x is not greater than 5")

# Incorrect (IndentationError):
# if x > 5:
# print("x is greater than 5")
```

---

# DAY 28 - 27 October 2026: Sets & `pop()` Behavior

## 57. Sets & `pop()` Behavior

`{}` creates an empty dictionary; use `set()` for an empty set.

```python
numbers = {1, 2, 3, 4, 5}
empty_set = set()
unique_set = {1, 2, 2, 3}
print(unique_set)  # {1, 2, 3}
```

## 58. `list.pop()` vs. `set.pop()`

* **`list.pop()`**: predictable, removes and returns the **last** item.
* **`set.pop()`**: arbitrary/unpredictable because sets are unordered.

```python
sample_list = [10, 20, 30]
print(sample_list.pop())  # 30

sample_set = {"apple", "banana", "cherry"}
print(sample_set.pop())   # arbitrary item
```

---

# DAY 29 - 28 October 2026: Set Mathematical Operations, Removal Methods & Membership

## 59. Set Mathematical Operations

```python
set1 = {1, 2, 3}
set2 = {3, 4, 5}

union_set = set1 | set2                 # {1, 2, 3, 4, 5}
intersection_set = set1 & set2          # {3}
difference_set = set1 - set2            # {1, 2}
symmetric_difference_set = set1 ^ set2  # {1, 2, 4, 5}
```

## 60. Mathematical Operations with Multiple Sets

```python
set1, set2, set3 = {1, 2, 3}, {2, 3, 4}, {3, 4, 5}
print(set1 & set2 & set3)  # {3}

set_a, set_b, set_c = {1, 2, 3, 4, 5}, {4, 5, 6}, {5, 6, 7}
print(set_a - set_b - set_c)  # {1, 2, 3}
```

## 61. Essential Set Removal Methods

* `discard(x)`: removes `x` if present; no error if missing.
* `remove(x)`: removes `x`; raises `KeyError` if missing.
* `clear()`: empties the set.

```python
my_set = {1, 2, 3}
my_set.discard(3)
my_set.discard(4)  # No error
my_set.remove(2)
my_set.clear()     # set()
```

## 62. Checking Element Presence

```python
my_set = {1, 2, 3}
print(2 in my_set)  # True
print(4 in my_set)  # False
```

---

# DAY 30 - 29 October 2026: Subsets & Supersets

## 63. Subsets and Supersets

```python
# Subset (<= or issubset())
print({1, 2} <= {1, 2, 3})  # True

# Proper Subset (<)
print({1, 2} < {1, 2})      # False

# Superset (>= or issuperset())
print({1, 2, 3} >= {1, 2})  # True

# Proper Superset (>)
print({1, 2, 3} > {1, 2})   # True
```

---

# DAY 31 - 01 November 2026: Guard Clauses

## 64. Guard Clauses

A guard clause handles errors/missing data at the start of a function and exits early with `return`, keeping main logic flat.

```python
def check_item(item_exists):
    if not item_exists:
        print("Item not found.")
        return

    print("Item processed successfully!")
```

---

# DAY 36 - 03 November 2026: Recursion, Lambda Sorting & Conditional Lambdas

## 65. Recursion

Every recursive function needs a **base case** and a **recursive step**.

```python
def factorial(n):
    if n == 1:
        return 1
    return n * factorial(n - 1)

print(factorial(5))  # 120

def recursive_reverse(s):
    if len(s) <= 1:
        return s
    return recursive_reverse(s[1:]) + s[0]

print(recursive_reverse("hello"))  # olleh
```

## 66. Advanced Sorting with `key=lambda`

```python
names = ["Alice", "Bob", "Charlie", "Diana"]
print(sorted(names, key=lambda x: len(x)))  # ['Bob', 'Alice', 'Diana', 'Charlie']

grades = {"Alice": 85, "Bob": 90, "Charlie": 78}
print(sorted(grades.items(), key=lambda x: x[1]))

numbers = [-10, 15, -20, 25]
print(sorted(numbers, key=lambda x: abs(x)))

data = [("Alice", 25), ("Bob", 30), ("Charlie", 25)]
print(sorted(data, key=lambda x: (x[1], x[0])))
```

## 67. Conditional Logic in Lambda Functions

```python
is_adult = lambda age: "Adult" if age >= 18 else "Minor"
print(is_adult(20))  # Adult
print(is_adult(15))  # Minor
```

---

# DAY 38 - 10 November 2026: Exception Handling

## 68. Exception Handling (`try-except`)

Common exceptions: `ValueError`, `TypeError`, `ZeroDivisionError`.

```python
try:
    num = int("abc")  # Raises ValueError
except ValueError:
    print("Invalid input! Please enter a number.")
```

---

# DAY 39 - 13 November 2026: `filter()`, `map()` & Multiple Exception Blocks

## 69. `filter()` Function

```python
numbers = [1, 2, 3, 4, 5, 6]
print(list(filter(lambda n: n % 2 == 0, numbers)))  # [2, 4, 6]

words = ["apple", "banana", "cherry", "date"]
print(list(filter(lambda word: len(word) > 5, words)))  # ['banana', 'cherry']
```

## 70. `map()` Function

```python
numbers = [1, 2, 3, 4, 5]
print(list(map(lambda n: n * n, numbers)))  # [1, 4, 9, 16, 25]
```

## 71. Multiple `except` Blocks

Place more specific exceptions before general ones.

```python
try:
    number = int(input("Enter a number: "))
    result = 10 / number
    print(result)
except ValueError:
    print("That's not a valid number!")
except ZeroDivisionError:
    print("Cannot divide by zero!")

try:
    pass
except (ValueError, TypeError):
    print("Invalid input type!")
```

## 72. `try-except` Block Overview

```python
try:
    pass  # Risky code
except Exception:
    pass  # Error handling
```

---

# DAY 40 - 16–17 November 2026: OOP Foundations: Classes, Objects, Attributes & Modules

## 73. OOP Foundations: Classes, Objects & Modules

A class is a blueprint; an object (instance) is built from it. Class names use `PascalCase`.

```python
class Car:
    pass

my_car = Car()
print(type(my_car))  # <class '__main__.Car'>
# from car import Car
```

## 74. Class Attributes vs. Instance Attributes

```python
class Dog:
    species = "Canis familiaris"  # Class attribute (shared)

dog1 = Dog()
dog1.name = "Nicky"
dog1.breed = "Siberian Husky"

class School:
    school_name = "Python Academy"

    def __init__(self, student_name):
        self.student_name = student_name

s1 = School("Alice")
School.school_name = "Python High School"
print(s1.school_name)  # Python High School
```

---

# DAY 41 - 18 & 20 November 2026: Constructors (`__init__`), Methods & Stateful Objects

## 75. Constructors (`__init__`), Default Parameters & Methods

```python
class Cat:
    def __init__(self, name, age=1):
        self.name = name
        self.age = age

    def greet(self):
        print(f"Meow, I am {self.name} ({self.age}).")

    def add(self, a, b):
        return a + b

whiskers = Cat("Whiskers")
whiskers.greet()
print(whiskers.add(5, 3))  # 8
```

## 76. Stateful Objects

```python
class Calculator:
    def __init__(self):
        self.result = 0

    def add(self, number):
        self.result += number
        return self.result

    def divide(self, number):
        if number == 0:
            print("Error: Division by zero")
            return self.result
        self.result /= number
        return self.result

    def clear(self):
        self.result = 0

calc = Calculator()
calc.add(5)
calc.divide(0)
```

---

# DAY 42 - 20 November 2026: Classmethods, Staticmethods, Decorators & `@property`

## 77. `@classmethod` and `@staticmethod`

* `@classmethod` receives `cls` (good for class state or alternative constructors).
* `@staticmethod` receives neither `self` nor `cls` (helper functions).

```python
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

print(MathHelper.add(5, 3))  # 8
```

## 78. Decorators (`@`) and `@property`

```python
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
        self.age = age

    @property
    def age(self):
        return self._age

    @age.setter
    def age(self, value):
        if value < 0:
            raise ValueError("Age cannot be negative")
        self._age = value
```

---

# DAY 43 - 21 November 2026: Encapsulation, Underscore Conventions (`_` vs. `__`), Getters/Setters & Name Mangling

## 79. Encapsulation & Underscore Conventions (`_attr` vs. `__attr`)

* `_attribute`: convention for "protected" / internal use.
* `__attribute`: "private" attribute triggering name mangling (`_ClassName__attribute`).

## 80. Getter & Setter Accessor Methods

```python
class Person:
    def __init__(self, name, age):
        self.__name = name
        self.__age = age

    def get_name(self):
        return self.__name

    def set_age(self, age):
        if age >= 0:
            self.__age = age
        else:
            print("Age must be positive!")
```

## 81. Name Mangling with Double Underscores

Direct `person.__name` raises `AttributeError`, though `person._Person__name` exists under the hood (discouraged).

---

# DAY 44 - 22 November 2026: Inheritance (`class Child(Parent):`) & `super()`

## 82. Inheritance (`class Child(Parent):`)

```python
class Animal:
    def __init__(self, name):
        self.name = name

    def info(self):
        print(f"I am {self.name}, an animal")

class DogWithBark(Animal):
    def bark(self):
        print(f"{self.name} says Woof!")

dog = DogWithBark("Buddy")
dog.info()
dog.bark()
```

## 83. Using `super()` in Constructors (`__init__`)

```python
class DogWithBreed(Animal):
    def __init__(self, name, breed):
        super().__init__(name)
        self.breed = breed
```

## 84. Using `super()` to Extend Methods

```python
class SoundAnimal:
    def make_sound(self):
        print("Generic animal sound")

class SoundDog(SoundAnimal):
    def make_sound(self):
        super().make_sound()
        print("Woof!")
```

---

# DAY 45 - 23 November 2026: Method Overriding, `super()` & Multiple Inheritance (`__mro__`)

## 85. Method Overriding

```python
class BaseAnimal:
    def __init__(self, name):
        self.name = name

    def make_sound(self):
        print("Some generic animal sound")

class OverridingDog(BaseAnimal):
    def make_sound(self):
        print("Woof! Woof!")
```

## 86. Using `super()` in Constructors & Methods

```python
class ParentPet:
    def __init__(self, name):
        self.name = name

    def make_sound(self):
        print("Generic pet sound")

class ChildPuppy(ParentPet):
    def __init__(self, name, breed):
        super().__init__(name)
        self.breed = breed

    def make_sound(self):
        super().make_sound()
        print("Woof!")
```

## 87. Multiple Inheritance & MRO (`__mro__`)

```python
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
        super().__init__(name)
        self.species = species

sparrow = Bird("Sparrow", "House sparrow")
print(Bird.__mro__)
```

---

# DAY 46 - 24 November 2026: Polymorphism (Method Overriding & Common Interfaces)

## 88. Polymorphism

Objects of different classes respond differently to the exact same method call through a common interface.

```python
class PolyAnimal:
    def speak(self):
        return "Animal makes a sound"

class PolyDog(PolyAnimal):
    def speak(self):
        return "Woof!"

class PolyCat(PolyAnimal):
    def speak(self):
        return "Meow!"
```

## 89. Polymorphism with Loops & Functions

```python
for animal in [PolyDog(), PolyCat(), PolyAnimal()]:
    print(animal.speak())
```

---

# DAY 47 - 25 November 2026: Duck Typing & Abstract Base Classes (`ABC` & `@abstractmethod`)

## 90. Duck Typing

Focuses on what an object **can do** rather than its class.

```python
class Duck:
    def swim(self): return "Duck swimming"
    def quack(self): return "Quack!"

class Person:
    def swim(self): return "Person swimming"
    def quack(self): return "Person imitating a duck: Quack!"

def make_it_swim_and_quack(obj):
    print(obj.swim())
    print(obj.quack())
```

## 91. Abstract Base Classes (`ABC` & `@abstractmethod`)

```python
from abc import ABC, abstractmethod

class Shape(ABC):
    @abstractmethod
    def area(self):
        pass

    @abstractmethod
    def perimeter(self):
        pass

    def describe(self):
        return "This is a shape"

class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return 3.14 * self.radius ** 2

    def perimeter(self):
        return 2 * 3.14 * self.radius
```

---

# DAY 48 - 26 November 2026: Information Hiding, Access Control (`_protected`, `__private`) & Name Mangling

## 92. Information Hiding & Controlled Access

* `public`: accessible anywhere
* `_protected`: internal & subclasses (by convention)
* `__private`: name-mangled to `_ClassName__member`

## 93. Access Levels in Action & Subclasses

```python
class BankAccount:
    def __init__(self, owner, balance, account_id):
        self.owner = owner
        self._balance = balance
        self.__account_id = account_id

class SavingsAccount(BankAccount):
    def show_balance(self):
        return self._balance  # Works in subclass
```

---

# DAY 49 - 27 November 2026: Magic / Dunder Methods (`__init__`, `__str__`, `__len__`)

## 94. Magic / Dunder Methods (`__init__`, `__str__`, `__len__`)

```python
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
print(my_book)       # Python Programming by John Smith
print(len(my_book))  # 350
```

---

# DAY 50 - 28 November 2026: Operator Overloading & Container Magic Methods (`CustomList`)

## 95. Operator Overloading

* `__add__` (`+`), `__sub__` (`-`), `__mul__` (`*`), `__eq__` (`==`), `__str__`

```python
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
```

## 96. Container Magic Methods (`CustomList`)

```python
class CustomList:
    def __init__(self, items=None):
        self.items = list(items) if items is not None else []

    def __len__(self): return len(self.items)
    def __getitem__(self, index): return self.items[index]
    def __setitem__(self, index, value): self.items[index] = value
    def __iter__(self): return iter(self.items)
    def __contains__(self, item): return item in self.items
```

---

# DAY 51 - 29 November 2026: Inheritance vs. Composition & Mixins

## 97. Inheritance vs. Composition

* **Inheritance ("is-a"):** tighter coupling, good for true hierarchies.
* **Composition ("has-a"):** looser coupling, delegates work to contained objects.

```python
class Engine:
    def start(self):
        return "Engine started"

class Car:
    def __init__(self):
        self.engine = Engine()  # Composition

    def start(self):
        return self.engine.start()
```

## 98. Mixins

Reusable classes meant to be combined via multiple inheritance rather than instantiated alone.

```python
import json

class JSONSerializableMixin:
    def to_json(self):
        return json.dumps(self.__dict__)

class User(JSONSerializableMixin):
    def __init__(self, name, email):
        self.name = name
        self.email = email
```

---

# DAY 52 - 30 November 2026: Method Types (`instance`, `@staticmethod`, `@classmethod`) & Factory Methods

## 99. Instance, Static & Class Methods

* Instance method: receives `self`
* `@staticmethod`: receives neither `self` nor `cls`
* `@classmethod`: receives `cls`

## 100. Class Methods & Alternative Constructors

```python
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
```

---

# DAY 53 - 01 December 2026: Context Managers (`with`, `__enter__` & `__exit__`)

## 101. Context Managers (`with`)

```python
with open("example.txt", "w") as file:
    file.write("Hello, world!")
```

## 102. Custom Context Managers (`__enter__` & `__exit__`)

```python
class MyContext:
    def __enter__(self):
        print("Entering the context")
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        print("Exiting the context")
        return False  # Don't suppress exceptions
```

## 103. Handling Exceptions in Context Managers

Inspect `exc_type` and `exc_val` inside `__exit__` to log or handle errors while cleaning up.

---

# DAY 54 - 02 December 2026: `*args`, `**kwargs` & Unpacking

## 104. `*args` (Variable Positional Arguments)

```python
class Calculator:
    def add_numbers(self, *args):
        return sum(args)

calc = Calculator()
print(calc.add_numbers(*[1, 2, 3, 4, 5]))  # 15
```

## 105. `**kwargs` (Variable Keyword Arguments)

```python
def make_profile(name, age=18, city="Unknown"):
    return f"{name}, {age}, {city}"

print(make_profile("Alice", **{"age": 25, "city": "Johannesburg"}))
```

## 106. Combining Parameters, `*args` & `**kwargs`

Order must be: `regular parameters -> *args -> **kwargs`.

---

# DAY 55 - 03 December 2026: Design Patterns, Singleton (`__new__`) & Factory Pattern

## 107. Design Patterns Overview & Categories

* **Creational:** Singleton, Factory
* **Structural:** Adapter, Decorator
* **Behavioral:** Observer, Strategy, Command

## 108. Singleton Pattern (`__new__`)

```python
class Singleton:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance
```

## 109. Factory Pattern

Creates objects without exposing instantiation logic to callers.

---

# DAY 56 - 04 December 2026: Behavioral Patterns: Observer & Strategy

## 110. Observer Pattern

One-to-many relationship where a subject notifies observers automatically when state changes.

## 111. Strategy Pattern

Encapsulates interchangeable algorithms (e.g., payment methods, sorting strategies) that can be swapped at runtime.

---

# DAY 57 - 05 December 2026: Design Patterns: Command, Adapter, Decorator & Template Method

## 112. Command Pattern

Encapsulates requests as objects to support queuing, logging, and undo operations.

## 113. Adapter Pattern

Wraps an incompatible class with the interface client code expects.

## 114. Decorator Pattern (Structural)

Wraps objects dynamically to add behavior without subclass explosion.

## 115. Template Method Pattern

Defines an algorithm skeleton in a base class while letting subclasses override specific steps.

---

# DAY 58 - 06 December 2026: Design Patterns (Decorator, Template Method, State, Composite) & OOP Practice

## 116. Decorator Pattern (Wrapping Objects)

```python
class Coffee:
    def cost(self): return 5
    def description(self): return "Simple coffee"

class MilkDecorator:
    def __init__(self, coffee): self.coffee = coffee
    def cost(self): return self.coffee.cost() + 2
    def description(self): return self.coffee.description() + " + Milk"
```

## 117. Template Method Pattern

Defines `process()` calling `read_data()`, `process_data()`, and `save_data()`.

## 118. State Pattern

Encapsulates state-specific behavior in separate classes (e.g., `RedState`, `GreenState`, `TrafficLight`).

## 119. Composite Pattern

Treats individual leaf objects (`MenuItem`) and composite collections (`Menu`) uniformly through a shared interface.

## 120. OOP Practice: `next()` & Guard Ordering

```python
# Lookup pattern:
# found = next((b for b in self.books if b.isbn == book_isbn), None)
```