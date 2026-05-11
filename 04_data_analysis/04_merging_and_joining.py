# ============================================================
# Tutorial 4: Merging and Joining DataFrames
# ============================================================
# Real-world data lives in multiple tables.
# pd.merge() lets you combine them — just like SQL JOINs.

import pandas as pd
import numpy as np

# ---- Sample data ----

employees = pd.DataFrame({
    "emp_id":     [1, 2, 3, 4, 5, 6],
    "name":       ["Alice", "Bob", "Carol", "Dave", "Eve", "Frank"],
    "dept_id":    [10, 20, 10, 30, 20, 99],   # 99 has no matching dept
    "salary":     [72000, 45000, 90000, 61000, 55000, 48000],
})

departments = pd.DataFrame({
    "dept_id":    [10, 20, 30, 40],   # 40 has no matching employee
    "dept_name":  ["HR", "Finance", "IT", "Marketing"],
    "budget":     [500000, 750000, 900000, 600000],
})

performance = pd.DataFrame({
    "emp_id": [1, 2, 3, 4, 5],    # Frank (6) has no performance record
    "score":  ["A", "C", "B", "A", "B"],
    "year":   [2023, 2023, 2023, 2023, 2023],
})

print("Employees:")
print(employees)
print("\nDepartments:")
print(departments)
print("\nPerformance:")
print(performance)


# ============================================================
# PART A: pd.merge — the main join function
# ============================================================
# how = 'inner'  — only rows matching on BOTH sides (default)
# how = 'left'   — all rows from left, NaN for unmatched right
# how = 'right'  — all rows from right, NaN for unmatched left
# how = 'outer'  — all rows from both, NaN where no match

# --- INNER JOIN: only matched employees ---
inner = pd.merge(employees, departments, on="dept_id", how="inner")
print("\n--- INNER JOIN ---")
print(inner)
# Frank (dept 99) is dropped — no matching department

# --- LEFT JOIN: keep all employees ---
left = pd.merge(employees, departments, on="dept_id", how="left")
print("\n--- LEFT JOIN ---")
print(left)
# Frank now appears with NaN in dept_name and budget

# --- RIGHT JOIN: keep all departments ---
right = pd.merge(employees, departments, on="dept_id", how="right")
print("\n--- RIGHT JOIN ---")
print(right)
# Marketing dept (id 40) appears with NaN employee values

# --- OUTER (FULL) JOIN: keep everything ---
outer = pd.merge(employees, departments, on="dept_id", how="outer")
print("\n--- OUTER JOIN ---")
print(outer)


# ============================================================
# PART B: Merging on columns with different names
# ============================================================

# Suppose departments used 'id' instead of 'dept_id'
depts_renamed = departments.rename(columns={"dept_id": "id"})

merged_diff = pd.merge(
    employees,
    depts_renamed,
    left_on="dept_id",
    right_on="id",
    how="left"
)
print("\n--- Merge with different key column names ---")
print(merged_diff)


# ============================================================
# PART C: Merging on the index
# ============================================================

depts_indexed = departments.set_index("dept_id")
emps_indexed  = employees.set_index("dept_id")

# left_index=True / right_index=True to join on index
merged_idx = pd.merge(
    employees,
    depts_indexed,
    left_on="dept_id",
    right_index=True,
    how="left"
)
print("\n--- Merge on index ---")
print(merged_idx)


# ============================================================
# PART D: Chaining multiple merges
# ============================================================

# Join employees → departments → performance
full = (
    employees
    .merge(departments,  on="dept_id",  how="left")
    .merge(performance,  on="emp_id",   how="left")
)
print("\n--- 3-table join ---")
print(full)


# ============================================================
# PART E: Handling duplicate column names (_x, _y suffix)
# ============================================================

# When both DataFrames have a column with the same name (other than the key):
df1 = pd.DataFrame({"id": [1, 2], "value": [10, 20]})
df2 = pd.DataFrame({"id": [1, 2], "value": [100, 200]})
merged = pd.merge(df1, df2, on="id", suffixes=("_original", "_updated"))
print("\n--- Duplicate column handling ---")
print(merged)


# ============================================================
# PART F: pd.concat — stacking DataFrames
# ============================================================
# concat stacks DataFrames either vertically (axis=0) or horizontally (axis=1).
# No key matching — rows/columns are just appended.

# Vertical stack (rows): combine two datasets with the same columns
q1 = pd.DataFrame({"name": ["Alice", "Bob"],   "salary": [72000, 45000], "quarter": ["Q1","Q1"]})
q2 = pd.DataFrame({"name": ["Carol", "Dave"],  "salary": [90000, 61000], "quarter": ["Q2","Q2"]})
q3 = pd.DataFrame({"name": ["Eve",   "Frank"],  "salary": [55000, 48000], "quarter": ["Q3","Q3"]})

combined = pd.concat([q1, q2, q3], ignore_index=True)
print("\n--- Vertical concat ---")
print(combined)

# Horizontal stack (columns): must have same index
base = employees[["emp_id", "name"]].set_index("emp_id")
scores = performance.set_index("emp_id")[["score"]]
side_by_side = pd.concat([base, scores], axis=1)
print("\n--- Horizontal concat ---")
print(side_by_side)


# ============================================================
# EXERCISES
# ============================================================
# 1. LEFT JOIN employees to performance. How many employees have
#    no performance record (NaN score)?
#
# 2. INNER JOIN employees and departments, then find the
#    average salary per department name.
#
# 3. Create a DataFrame for bonuses:
#    emp_id=[1,3,5], bonus_2023=[5000,9000,4000]
#    Merge it into the employees table (left join).
#    Fill NaN bonuses with 0.
