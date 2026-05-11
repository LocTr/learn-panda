# ============================================================
# Tutorial 1: Variables and Data Types
# ============================================================
# Python is dynamically typed — you don't declare types.
# Python figures out the type from the value you assign.

# ----- 1. Basic Types -----

# Integer (whole number)
age = 30
print(age)           # 30
print(type(age))     # <class 'int'>

# Float (decimal number)
salary = 55000.50
print(salary)        # 55000.5
print(type(salary))  # <class 'float'>

# String (text) — use single or double quotes
name = "Alice"
department = 'Engineering'
print(name, department)

# Boolean (True / False — capital first letter)
is_active = True
is_manager = False
print(is_active, is_manager)  # True False

# NoneType — represents "no value"
bonus = None
print(bonus)         # None
print(type(bonus))   # <class 'NoneType'>


# ----- 2. Checking and Converting Types -----

# isinstance() — check if a value is a certain type
print(isinstance(age, int))      # True
print(isinstance(name, str))     # True
print(isinstance(salary, float)) # True

# Type conversion (casting)
age_str = str(age)           # int  -> str  : "30"
salary_int = int(salary)     # float -> int : 55000  (truncates, no rounding)
score_str = "95"
score_int = int(score_str)   # str  -> int  : 95
score_float = float(score_str)  # str -> float: 95.0

print(age_str, type(age_str))          # 30 <class 'str'>
print(salary_int, type(salary_int))    # 55000 <class 'int'>
print(score_int, score_float)          # 95  95.0


# ----- 3. Strings in Depth -----

full_name = "  john doe  "

# Common string methods
print(full_name.strip())        # "john doe"   — remove whitespace
print(full_name.strip().title()) # "John Doe"  — title-case
print(full_name.upper())        # "  JOHN DOE  "
print(full_name.lower())        # "  john doe  "
print(full_name.strip().replace("doe", "smith"))  # "john smith"

# f-strings — embed expressions directly in strings (Python 3.6+)
first = "Alice"
dept  = "HR"
level = 3
message = f"Employee {first} works in {dept} at level {level}."
print(message)

# String slicing  [start : stop : step]
greeting = "Hello, World!"
print(greeting[0])       # H
print(greeting[7:12])    # World
print(greeting[:5])      # Hello
print(greeting[-6:-1])   # World
print(greeting[::-1])    # !dlroW ,olleH   (reversed)

# Check membership
print("World" in greeting)   # True
print("Python" in greeting)  # False

# Split and join
csv_line = "Alice,30,HR,Manager"
parts = csv_line.split(",")     # ['Alice', '30', 'HR', 'Manager']
print(parts)
rejoined = " | ".join(parts)    # 'Alice | 30 | HR | Manager'
print(rejoined)


# ----- 4. Multiple Assignment & Swapping -----

x, y, z = 10, 20, 30
print(x, y, z)   # 10 20 30

# Swap without a temp variable
x, y = y, x
print(x, y)      # 20 10


# ----- 5. Constants (by convention) -----
# Python has no built-in constant keyword.
# Use ALL_CAPS to signal "do not change this".
MAX_SALARY = 200_000   # underscores allowed in numbers for readability
PI = 3.14159
print(MAX_SALARY, PI)


# ============================================================
# EXERCISES
# ============================================================
# 1. Create a variable `employee_name` with your name.
#    Strip any extra whitespace and print it in title-case.
#
# 2. You have a string age "twenty-five".
#    Try int("twenty-five") — what error do you get?
#    What should you do instead?
#
# 3. Build an f-string that prints:
#    "Alice (age 30) earns $55000 per year."
#    using separate variables for name, age, and salary.
