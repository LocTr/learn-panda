# ============================================================
# Tutorial 3: Functions
# ============================================================

# ----- 1. Defining and Calling Functions -----

def greet(name):
    """Return a greeting string for the given name."""
    return f"Hello, {name}!"

print(greet("Alice"))    # Hello, Alice!
print(greet("Bob"))      # Hello, Bob!


# ----- 2. Parameters: positional, default, keyword -----

def describe_employee(name, department, level=1):
    """
    Parameters:
        name       — required positional argument
        department — required positional argument
        level      — optional with default value 1
    """
    return f"{name} | {department} | Level {level}"

# Positional
print(describe_employee("Alice", "HR"))         # Alice | HR | Level 1
# With keyword arguments (order doesn't matter)
print(describe_employee(department="Finance", name="Bob", level=3))  # Bob | Finance | Level 3


# ----- 3. *args — variable number of positional arguments -----

def total_salary(*amounts):
    """Sum any number of salary values."""
    return sum(amounts)

print(total_salary(50000, 65000, 72000))   # 187000


# ----- 4. **kwargs — variable number of keyword arguments -----

def build_profile(**fields):
    """Build a dict from any keyword arguments."""
    return fields

profile = build_profile(name="Alice", age=30, dept="HR", manager=True)
print(profile)
# {'name': 'Alice', 'age': 30, 'dept': 'HR', 'manager': True}


# ----- 5. Return values -----

def salary_stats(salaries):
    """Return min, max, and average of a salary list."""
    mn  = min(salaries)
    mx  = max(salaries)
    avg = sum(salaries) / len(salaries)
    return mn, mx, avg   # returns a tuple

data = [45000, 72000, 55000, 90000, 61000]
low, high, mean = salary_stats(data)    # unpacking the tuple
print(f"Min: ${low:,}  Max: ${high:,}  Avg: ${mean:,.0f}")


# ----- 6. Lambda functions (anonymous, one-expression) -----

# Regular function
def double(x):
    return x * 2

# Same thing as a lambda
double_lambda = lambda x: x * 2

print(double(5))          # 10
print(double_lambda(5))   # 10

# Lambdas shine inside sorted() / map() / filter()
employees = [("Alice", 72000), ("Bob", 45000), ("Carol", 90000)]

# Sort by salary (second element)
by_salary = sorted(employees, key=lambda emp: emp[1])
print(by_salary)   # [('Bob', 45000), ('Alice', 72000), ('Carol', 90000)]

# map — apply a function to every element, returns an iterator
salaries_after_tax = list(map(lambda s: s * 0.8, [50000, 60000, 70000]))
print(salaries_after_tax)   # [40000.0, 48000.0, 56000.0]

# filter — keep elements where function returns True
high_salaries = list(filter(lambda s: s > 55000, data))
print(high_salaries)   # [72000, 90000, 61000]


# ----- 7. Scope: local vs global -----

threshold = 60_000   # global variable

def classify_salary(salary):
    # 'threshold' is read from the enclosing global scope
    if salary >= threshold:
        result = "High"   # 'result' is local to this function
    else:
        result = "Low"
    return result

print(classify_salary(72000))   # High
print(classify_salary(45000))   # Low

# Avoid modifying globals inside functions — pass values as arguments instead.


# ----- 8. Docstrings and help() -----

def clean_name(raw):
    """
    Strip whitespace and convert to title-case.

    Args:
        raw (str): The raw name string, possibly with leading/trailing spaces.

    Returns:
        str: Cleaned, title-cased name.

    Example:
        >>> clean_name("  alice ")
        'Alice'
    """
    return raw.strip().title()

help(clean_name)    # prints the docstring
print(clean_name("  alice "))   # Alice


# ----- 9. Practical example — reusable HR helpers -----

def parse_age(value):
    """Convert age to int, returning None for invalid/missing values."""
    try:
        return int(float(str(value).strip()))
    except ValueError:
        return None

def parse_salary(value):
    """Convert salary to float, handling text like 'SIXTY THOUSAND'."""
    word_map = {"SIXTY THOUSAND": 60000, "SEVENTY THOUSAND": 70000}
    cleaned = str(value).strip().upper()
    if cleaned in word_map:
        return word_map[cleaned]
    try:
        return float(cleaned)
    except ValueError:
        return None

print(parse_age("30"))           # 30
print(parse_age("thirty"))       # None
print(parse_age("nan"))          # None
print(parse_salary("72000"))     # 72000.0
print(parse_salary("SIXTY THOUSAND"))  # 60000


# ============================================================
# EXERCISES
# ============================================================
# 1. Write a function `calculate_bonus(salary, performance)`
#    that returns:
#      10% of salary for "A", 7% for "B", 5% for "C", 0 otherwise.
#
# 2. Write a function `standardize_department(name)` that:
#    - Strips whitespace
#    - Returns title-case
#    - Replaces "IT" with "Information Technology"
#
# 3. Use filter() + lambda to keep only employees with
#    performance in ("A", "B") from this list:
#    employees = [("Alice","A"), ("Bob","C"), ("Carol","B"), ("Dave","F")]
