# ============================================================
# Tutorial 1: Series and DataFrames — the core building blocks
# ============================================================
# pandas = Panel Data
# Two key data structures:
#   Series    — 1-D labelled array  (like a single spreadsheet column)
#   DataFrame — 2-D labelled table  (like a full spreadsheet)

import pandas as pd
import numpy as np

print(f"pandas version: {pd.__version__}")


# ============================================================
# PART A: Series
# ============================================================

# ----- Create a Series -----

# From a list (index defaults to 0, 1, 2, …)
salaries = pd.Series([72000, 45000, 90000, 61000, 55000])
print(salaries)
# 0    72000
# 1    45000
# ...
# dtype: int64

# With a custom index
named = pd.Series(
    [72000, 45000, 90000],
    index=["Alice", "Bob", "Carol"],
    name="Salary"
)
print(named)
# Alice    72000
# Bob      45000
# Carol    90000
# Name: Salary, dtype: int64

# From a dictionary — keys become the index
dept_headcount = pd.Series({"HR": 5, "Finance": 8, "IT": 12, "Sales": 6})
print(dept_headcount)


# ----- Accessing elements -----

print(named["Alice"])        # 72000   — by label
print(named.iloc[0])         # 72000   — by integer position
print(named[["Alice","Carol"]])  # two elements by label list


# ----- Vectorised operations (no loops needed!) -----

# All arithmetic operations apply element-wise
after_tax = named * 0.8
print(after_tax)

bonus = named.where(named >= 70_000, named * 1.10)   # 10% bonus for high earners
print(bonus)

# Common aggregations
print(named.sum())    # 207000
print(named.mean())   # 69000.0
print(named.max())    # 90000
print(named.idxmax()) # Carol  — index label of the maximum


# ----- Boolean masking -----

high = named[named >= 70_000]   # filter: keep only high salaries
print(high)


# ============================================================
# PART B: DataFrame
# ============================================================

# ----- Create from a list of dicts -----

data = [
    {"name": "Alice",  "department": "HR",      "salary": 72000, "performance": "A"},
    {"name": "Bob",    "department": "Finance",  "salary": 45000, "performance": "C"},
    {"name": "Carol",  "department": "IT",       "salary": 90000, "performance": "B"},
    {"name": "Dave",   "department": "HR",       "salary": 61000, "performance": "A"},
    {"name": "Eve",    "department": "Finance",  "salary": 55000, "performance": "B"},
]
df = pd.DataFrame(data)
print(df)
#     name department  salary performance
# 0  Alice         HR   72000           A
# 1    Bob    Finance   45000           C
# 2  Carol         IT   90000           B
# ...


# ----- Create from a dict of lists (column-first format) -----

df2 = pd.DataFrame({
    "name":        ["Alice", "Bob", "Carol"],
    "salary":      [72000,   45000, 90000],
    "department":  ["HR",    "Finance", "IT"],
})
print(df2)


# ----- Core inspection attributes -----

print("\n--- Shape ---")
print(df.shape)        # (5, 4)  → (rows, columns)

print("\n--- Column names ---")
print(df.columns.tolist())

print("\n--- Index ---")
print(df.index.tolist())   # [0, 1, 2, 3, 4]

print("\n--- Data types ---")
print(df.dtypes)

print("\n--- First 3 rows ---")
print(df.head(3))

print("\n--- Last 2 rows ---")
print(df.tail(2))

print("\n--- Quick summary ---")
print(df.info())          # column names, non-null counts, dtypes

print("\n--- Numeric stats ---")
print(df.describe())      # count, mean, std, min, quartiles, max


# ----- Accessing columns -----

print(df["name"])          # Series
print(df[["name","salary"]])  # DataFrame with two columns
print(df.salary)           # attribute access (works when name has no spaces)


# ----- Accessing rows -----

# .loc  — by label (index label or boolean array)
print(df.loc[0])            # row at index label 0
print(df.loc[1:3])          # rows 1, 2, 3  (inclusive!)

# .iloc — by integer position (like Python list indexing)
print(df.iloc[0])           # first row
print(df.iloc[-1])          # last row
print(df.iloc[0:3])         # first 3 rows (exclusive end)
print(df.iloc[0:3, 1:3])    # first 3 rows, columns 1 and 2


# ----- Accessing a single cell -----

print(df.loc[2, "salary"])    # 90000
print(df.iloc[2, 2])          # 90000


# ----- Adding and dropping columns -----

df["annual_bonus"] = df["salary"] * 0.10
print(df.head(2))

df_no_bonus = df.drop(columns=["annual_bonus"])
print(df_no_bonus.head(2))

# Add a column derived from another
df["senior"] = df["salary"] >= 70_000
print(df[["name", "salary", "senior"]])


# ----- Renaming columns -----

df_renamed = df.rename(columns={"name": "employee_name", "department": "dept"})
print(df_renamed.columns.tolist())


# ----- Resetting the index -----

df_reset = df.reset_index(drop=True)   # drop=True discards the old index
print(df_reset)


# ============================================================
# EXERCISES
# ============================================================
# 1. Create a Series of 5 employees' ages (any values) with their
#    names as the index.  Print the average age.
#
# 2. Build a DataFrame with columns: name, department, salary, years_experience.
#    Add a column 'salary_per_year' = salary / years_experience.
#
# 3. Print only the rows where salary > 60000 using boolean masking.
