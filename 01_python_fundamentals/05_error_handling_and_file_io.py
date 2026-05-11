# ============================================================
# Tutorial 5: Error Handling and File I/O
# ============================================================

# ----- 1. try / except / else / finally -----
# When Python can't do what you ask, it raises an Exception.
# Wrap risky code in try/except to handle it gracefully.

# Basic try/except
raw_age = "thirty"
try:
    age = int(raw_age)
except ValueError as e:
    age = None
    print(f"Could not convert age: {e}")   # Could not convert age: invalid literal ...

print(f"Parsed age: {age}")   # None

# Multiple except clauses
def safe_divide(a, b):
    try:
        result = a / b
    except ZeroDivisionError:
        return None
    except TypeError as e:
        print(f"Type error: {e}")
        return None
    else:
        # 'else' runs only if NO exception was raised
        return result
    finally:
        # 'finally' ALWAYS runs — good for clean-up
        pass   # nothing to clean up here

print(safe_divide(10, 2))    # 5.0
print(safe_divide(10, 0))    # None
print(safe_divide(10, "2"))  # TypeError message, None

# Raising your own exceptions
def set_salary(value):
    if not isinstance(value, (int, float)):
        raise TypeError(f"Salary must be a number, got {type(value).__name__}")
    if value < 0:
        raise ValueError("Salary cannot be negative")
    return value

try:
    set_salary("high")
except TypeError as e:
    print(e)

try:
    set_salary(-5000)
except ValueError as e:
    print(e)


# ----- 2. Writing to a file -----

# 'w' = write (creates or overwrites)
# 'a' = append (adds to end)
# 'r' = read (default)
# Always use the 'with' statement — it closes the file automatically

output_path = "output/sample_report.txt"

import os
os.makedirs("output", exist_ok=True)  # create folder if it doesn't exist

with open(output_path, "w", encoding="utf-8") as f:
    f.write("Employee Report\n")
    f.write("=" * 40 + "\n")
    employees = [
        ("Alice",  "HR",      72000),
        ("Bob",    "Finance", 45000),
        ("Carol",  "IT",      90000),
    ]
    for name, dept, salary in employees:
        f.write(f"{name:<10} {dept:<12} ${salary:>10,}\n")

print(f"File written: {output_path}")


# ----- 3. Reading from a file -----

with open(output_path, "r", encoding="utf-8") as f:
    content = f.read()   # read entire file as one string
print(content)

# Read line by line (memory-efficient for large files)
with open(output_path, "r", encoding="utf-8") as f:
    for line in f:
        print(repr(line))   # repr shows \n characters

# Read all lines into a list
with open(output_path, "r", encoding="utf-8") as f:
    lines = f.readlines()

print(f"Total lines: {len(lines)}")


# ----- 4. Reading a CSV manually (before pandas) -----
# In real data work you'll use pandas for CSV, but this shows what's underneath.

import csv

csv_path = "../data/messy_HR_data.csv"

try:
    with open(csv_path, "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        rows = list(reader)
    print(f"Loaded {len(rows)} rows")
    print("Columns:", list(rows[0].keys()))
    print("First row:", rows[0])
except FileNotFoundError:
    print(f"File not found: {csv_path}")


# ----- 5. Writing a CSV manually -----

csv_out = "output/sample_employees.csv"

with open(csv_out, "w", newline="", encoding="utf-8") as f:
    fieldnames = ["Name", "Department", "Salary"]
    writer = csv.DictWriter(f, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows([
        {"Name": "Alice",  "Department": "HR",      "Salary": 72000},
        {"Name": "Bob",    "Department": "Finance",  "Salary": 45000},
        {"Name": "Carol",  "Department": "IT",       "Salary": 90000},
    ])

print(f"CSV written: {csv_out}")


# ----- 6. Working with file paths (os and pathlib) -----

from pathlib import Path

p = Path("output/sample_report.txt")
print(p.exists())      # True / False
print(p.name)          # sample_report.txt
print(p.stem)          # sample_report
print(p.suffix)        # .txt
print(p.parent)        # output

# List all .csv files in a directory
data_dir = Path("../data")
if data_dir.exists():
    for csv_file in data_dir.glob("*.csv"):
        print(csv_file)


# ============================================================
# EXERCISES
# ============================================================
# 1. Write a function `safe_parse_salary(value)` that:
#    - Tries to convert `value` to float
#    - Returns None if conversion fails (ValueError)
#    - Raises TypeError if `value` is not a str or number
#
# 2. Write the results of safe_parse_salary to a text file,
#    one value per line, for this input list:
#    raw = ["72000", "SIXTY THOUSAND", "45000", "nan", "90000"]
#
# 3. Read the file back and print only the lines that
#    are NOT "None".
