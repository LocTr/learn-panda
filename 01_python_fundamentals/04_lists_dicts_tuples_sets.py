# ============================================================
# Tutorial 4: Lists, Dictionaries, Tuples, and Sets
# ============================================================

# ----- 1. Lists — ordered, mutable, allow duplicates -----

scores = [88, 95, 72, 60, 91]

# Indexing and slicing
print(scores[0])       # 88   (first)
print(scores[-1])      # 91   (last)
print(scores[1:4])     # [95, 72, 60]  (index 1 up to but not including 4)
print(scores[:3])      # [88, 95, 72]
print(scores[::2])     # [88, 72, 91]  (every other element)

# Mutating a list
scores.append(84)          # add to end
scores.insert(2, 100)      # insert at index 2
removed = scores.pop()     # remove & return last element
scores.remove(60)          # remove first occurrence of 60
print(scores)

# Useful list methods
numbers = [3, 1, 4, 1, 5, 9, 2, 6]
print(sorted(numbers))           # [1, 1, 2, 3, 4, 5, 6, 9]  — new list
numbers.sort()                   # sort in-place
print(numbers)
print(numbers.count(1))          # 2  — how many times 1 appears
print(numbers.index(5))          # 4  — index of first 5

# Nested list (like a 2-D table)
table = [
    ["Alice",  "HR",      72000],
    ["Bob",    "Finance", 45000],
    ["Carol",  "IT",      90000],
]
print(table[1][2])   # 45000  (row 1, column 2)

# List comprehension (covered in control flow, revisited here)
doubled = [x * 2 for x in numbers]
even    = [x for x in numbers if x % 2 == 0]
print(doubled)
print(even)


# ----- 2. Dictionaries — key→value, ordered (Python 3.7+), mutable -----

employee = {
    "name":        "Alice",
    "age":         30,
    "department":  "HR",
    "salary":      72000,
    "is_manager":  True,
}

# Access
print(employee["name"])               # Alice
print(employee.get("bonus", "N/A"))   # N/A  (safe — won't raise KeyError)

# Modify
employee["salary"] = 75000          # update existing key
employee["performance"] = "A"       # add new key
del employee["is_manager"]          # remove a key

print(employee)

# Iterate
for key in employee:
    print(f"  {key}: {employee[key]}")

for key, value in employee.items():   # .items() gives (key, value) pairs
    print(f"  {key!r}: {value!r}")

print(list(employee.keys()))     # list of keys
print(list(employee.values()))   # list of values

# Check key existence
print("salary" in employee)     # True
print("bonus"  in employee)     # False

# dict.setdefault — add key only if it doesn't exist
employee.setdefault("bonus", 0)
print(employee["bonus"])   # 0

# Dictionary comprehension
raw_salaries = {"Alice": 72000, "Bob": 45000, "Carol": 90000}
after_tax = {name: sal * 0.8 for name, sal in raw_salaries.items()}
print(after_tax)

# Merging dicts (Python 3.9+: use  |  operator)
defaults = {"level": 1, "department": "Unknown"}
overrides = {"department": "HR", "salary": 72000}
merged = defaults | overrides
print(merged)   # {'level': 1, 'department': 'HR', 'salary': 72000}


# ----- 3. Tuples — ordered, immutable (cannot change after creation) -----

point   = (10, 20)
rgb     = (255, 128, 0)
single  = (42,)   # trailing comma required for single-element tuple

# Indexing works like lists
print(point[0], point[1])   # 10 20

# Unpacking
x, y = point
r, g, b = rgb
print(f"x={x}, y={y}")
print(f"R={r}, G={g}, B={b}")

# Tuples are hashable → can be used as dict keys or in sets
location_data = {
    (40.7128, -74.0060): "New York",
    (51.5074, -0.1278):  "London",
}
print(location_data[(40.7128, -74.0060)])

# named tuple — like a lightweight class
from collections import namedtuple
Employee = namedtuple("Employee", ["name", "department", "salary"])
alice = Employee("Alice", "HR", 72000)
print(alice.name)       # Alice
print(alice.salary)     # 72000
print(alice)            # Employee(name='Alice', department='HR', salary=72000)


# ----- 4. Sets — unordered, no duplicates, mutable -----

departments_a = {"HR", "Finance", "IT"}
departments_b = {"IT", "Sales", "Marketing"}

# Set operations
print(departments_a | departments_b)   # union        — all unique departments
print(departments_a & departments_b)   # intersection — departments in both
print(departments_a - departments_b)   # difference   — in A but not B
print(departments_a ^ departments_b)   # symmetric difference — in either but not both

# Membership test is O(1) — very fast
print("HR" in departments_a)    # True

# Remove duplicates from a list
names = ["Alice", "Bob", "Alice", "Carol", "Bob", "Alice"]
unique_names = list(set(names))
print(unique_names)   # order may vary

# Convert list → set to deduplicate, then back to list (sorted for consistency)
unique_sorted = sorted(set(names))
print(unique_sorted)   # ['Alice', 'Bob', 'Carol']


# ----- 5. Choosing the right collection -----
# Use a LIST  when:  order matters, duplicates are ok, you need indexing
# Use a DICT  when:  you need key→value lookup
# Use a TUPLE when:  data should not change (coordinates, records, dict keys)
# Use a SET   when:  you need uniqueness or fast membership tests


# ============================================================
# EXERCISES
# ============================================================
# 1. Given this list of raw department names (with duplicates and messy case):
#    raw = ["hr", " Finance", "IT ", "hr", "SALES", "finance"]
#    Produce a sorted list of unique, title-cased department names.
#
# 2. Create a dictionary that maps each employee name to their salary
#    from these two lists:
#    names    = ["Alice", "Bob", "Carol"]
#    salaries = [72000, 45000, 90000]
#    Hint: use zip().
#
# 3. Using the dictionary from exercise 2, build a new dict
#    containing only employees earning above 60000.
