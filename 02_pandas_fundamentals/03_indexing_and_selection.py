# ============================================================
# Tutorial 3: Indexing and Selection
# ============================================================
# Knowing how to select exactly the rows/columns you want is
# one of the most important pandas skills.

import pandas as pd

DATA_PATH = "../data/messy_HR_data.csv"
df = pd.read_csv(DATA_PATH)
df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")

print(df.head())
print(df.columns.tolist())


# ============================================================
# PART A: Column Selection
# ============================================================

# Single column → Series
name_col = df["name"]
print(type(name_col))   # <class 'pandas.core.series.Series'>

# Multiple columns → DataFrame
subset = df[["name", "department", "salary"]]
print(subset.head())

# All columns except one
no_email = df.drop(columns=["email"])
print(no_email.columns.tolist())


# ============================================================
# PART B: Row Selection
# ============================================================

# --- .iloc — integer position (like Python lists, exclusive end) ---

print(df.iloc[0])        # first row as a Series
print(df.iloc[0:3])      # first 3 rows
print(df.iloc[-1])       # last row
print(df.iloc[[0, 5, 10]])  # rows at positions 0, 5, 10

# --- .loc — label-based (inclusive end for slices) ---
# With default integer index, .loc and .iloc behave similarly,
# but .loc is label-based so end IS included.

print(df.loc[0:2])       # rows 0, 1, 2  (3 rows, end inclusive)

# Set a meaningful index first
df_idx = df.set_index("name")
print(df_idx.loc["alice"])       # all rows where name == 'alice'
# Note: values may have leading spaces — will show later in cleaning tutorial

# Reset to default integer index
df_idx = df_idx.reset_index()


# ============================================================
# PART C: Boolean (Conditional) Selection
# ============================================================

# Single condition
hr_mask = df["department"] == "HR"
print(hr_mask.head())     # True/False Series

hr_df = df[hr_mask]
print(hr_df)

# One-liner
print(df[df["department"] == "Finance"])

# Multiple conditions — use & (and) | (or), wrap each in parentheses!
high_earners_in_it = df[(df["department"] == "IT") & (df["salary"] >= 60_000)]
print(high_earners_in_it)

hr_or_finance = df[(df["department"] == "HR") | (df["department"] == "Finance")]
print(hr_or_finance.shape)

# Negate with ~
not_hr = df[~(df["department"] == "HR")]
print(not_hr.shape)

# .isin() — match against a list of values
target_depts = ["HR", "IT", "Finance"]
df_target = df[df["department"].isin(target_depts)]
print(df_target["department"].unique())

# .between() — inclusive range
# salary is object dtype due to 'SIXTY THOUSAND' text — we'll handle that in cleaning
# For now convert just for demonstration
numeric_salary = pd.to_numeric(df["salary"], errors="coerce")
mid_range = df[numeric_salary.between(55_000, 75_000)]
print(mid_range[["name", "salary"]])

# .str.contains() — substring match (regex by default)
has_email = df[df["email"].str.contains("@", na=False)]
print(f"Rows with valid-looking email: {len(has_email)}")

# isna() / notna() — filter missing values
missing_age = df[df["age"].isna()]
print(f"Rows with missing age: {len(missing_age)}")

complete_rows = df[df.notna().all(axis=1)]
print(f"Fully complete rows: {len(complete_rows)}")


# ============================================================
# PART D: .loc with both row and column selection
# ============================================================

# df.loc[row_selector, column_selector]
print(df.loc[df["department"] == "HR", ["name", "salary", "performance_score"]])

# df.iloc[row_positions, column_positions]
print(df.iloc[0:5, [0, 2, 7]])   # first 5 rows, columns 0, 2, 7


# ============================================================
# PART E: .query() — SQL-like string syntax
# ============================================================

# Rename columns to work with .query() (no spaces)
print(df.query("department == 'HR'"))
print(df.query("department in ['HR', 'IT']"))

# Use @ to reference a Python variable inside a query string
min_sal = 65_000
# salary column has mixed types — convert first
df["salary_num"] = pd.to_numeric(df["salary"], errors="coerce")
print(df.query("salary_num >= @min_sal")[["name", "department", "salary_num"]])


# ============================================================
# PART F: Updating values with .loc
# ============================================================

df_copy = df.copy()
# Set salary to 0 for all rows where salary is NaN
df_copy.loc[df_copy["salary_num"].isna(), "salary_num"] = 0
print(df_copy["salary_num"].isna().sum())   # 0


# ============================================================
# EXERCISES
# ============================================================
# 1. Select only rows in the 'Marketing' department.
#    Print how many there are.
#
# 2. Find all employees with a performance_score of 'A' or 'B'.
#    Select only the 'name', 'department', 'performance_score' columns.
#
# 3. Using .query(), find employees in 'Finance' with salary > 60000.
#    (You will need to convert salary to numeric first.)
