# ============================================================
# Tutorial 1: GroupBy and Aggregation
# ============================================================
# groupby lets you split the data into groups, apply a function
# to each group, and combine the results — the "split-apply-combine" pattern.

import pandas as pd
import numpy as np

# Use the clean dataset produced by tutorial 03/04
try:
    df = pd.read_csv("../data/clean_HR_data.csv")
    print(f"Loaded clean data: {df.shape}")
except FileNotFoundError:
    # Fallback: load and minimally clean the raw data
    df = pd.read_csv("../data/messy_HR_data.csv")
    df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")
    df["salary"] = pd.to_numeric(df["salary"], errors="coerce")
    df["age"]    = pd.to_numeric(df["age"],    errors="coerce")
    print(f"Loaded raw data (fallback): {df.shape}")

print(df.head())


# ============================================================
# PART A: Basic groupby + single aggregation
# ============================================================

# Mean salary per department
dept_salary = df.groupby("department")["salary"].mean().round(0)
print("\n--- Average salary by department ---")
print(dept_salary.sort_values(ascending=False))

# Count of employees per department
dept_count = df.groupby("department")["name"].count()
print("\n--- Employee count by department ---")
print(dept_count.sort_values(ascending=False))

# Equivalent with .size() — counts ALL rows including NaN
dept_size = df.groupby("department").size()
print(dept_size)

# Sum of salaries per department
dept_total = df.groupby("department")["salary"].sum()
print("\n--- Total salary spend by department ---")
print(dept_total.sort_values(ascending=False))


# ============================================================
# PART B: Multiple aggregations with .agg()
# ============================================================

# Apply several functions at once to one column
salary_stats = df.groupby("department")["salary"].agg(
    count="count",
    mean="mean",
    median="median",
    min="min",
    max="max",
    std="std"
).round(0)

print("\n--- Salary stats by department ---")
print(salary_stats)

# Apply different aggregations to different columns
multi_agg = df.groupby("department").agg(
    employee_count=("name",   "count"),
    avg_salary    =("salary", "mean"),
    avg_age       =("age",    "mean"),
).round(1)

print("\n--- Multi-column aggregation ---")
print(multi_agg)


# ============================================================
# PART C: Group by multiple columns
# ============================================================

# Mean salary by department + gender
dept_gender = df.groupby(["department", "gender"])["salary"].mean().round(0)
print("\n--- Avg salary by department × gender ---")
print(dept_gender)

# Unstack — pivot the innermost index level into columns
dept_gender_wide = dept_gender.unstack(level="gender")
print("\n--- Wide format (gender as columns) ---")
print(dept_gender_wide.round(0))

# Count employees by department + performance
perf_dist = df.groupby(["department", "performance_score"]).size().unstack(fill_value=0)
print("\n--- Performance distribution by department ---")
print(perf_dist)


# ============================================================
# PART D: transform() — broadcast group-level results back to rows
# ============================================================
# Unlike agg() which reduces to one row per group,
# transform() returns a value for EVERY row (same shape as input).

df["dept_avg_salary"] = df.groupby("department")["salary"].transform("mean").round(0)
df["salary_vs_avg"]   = (df["salary"] - df["dept_avg_salary"]).round(0)

print("\n--- Salary vs. department average ---")
print(df[["name", "department", "salary", "dept_avg_salary", "salary_vs_avg"]].head(10))


# ============================================================
# PART E: filter() — keep/remove entire groups
# ============================================================
# Keep only departments with more than 4 employees

large_depts = df.groupby("department").filter(lambda g: len(g) > 4)
print("\n--- Departments with > 4 employees ---")
print(large_depts["department"].unique())


# ============================================================
# PART F: Named aggregations (clean column names)
# ============================================================

summary = (
    df.groupby("department")
    .agg(
        n_employees       = ("name",    "count"),
        avg_salary        = ("salary",  "mean"),
        top_performer_pct = ("performance_score",
                             lambda s: (s == "A").sum() / len(s) * 100),
    )
    .round(1)
    .sort_values("avg_salary", ascending=False)
    .reset_index()
)

print("\n--- Department summary ---")
print(summary.to_string(index=False))


# ============================================================
# PART G: Iterating over groups (useful for debugging)
# ============================================================

for dept_name, group_df in df.groupby("department"):
    print(f"\n{dept_name}: {len(group_df)} employees, avg salary ${group_df['salary'].mean():,.0f}")
    # Uncomment to see the full group:
    # print(group_df[["name","salary","performance_score"]])


# ============================================================
# EXERCISES
# ============================================================
# 1. Find the department with the highest MEDIAN salary.
#
# 2. For each position (Manager, Director, etc.), compute:
#    - Number of employees
#    - Average salary
#    - Most common performance score (hint: use lambda + .mode())
#
# 3. Add a column 'above_dept_median' = True if the employee's
#    salary is above their department's median salary.
#    (Use transform with 'median'.)
