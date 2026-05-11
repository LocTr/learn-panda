# ============================================================
# Tutorial 2: Reading and Writing Data
# ============================================================
# pandas can read from (and write to) CSV, Excel, JSON, SQL, and more.
# We focus on CSV here because that's the most common format.

import pandas as pd
from pathlib import Path

DATA_PATH = "../data/messy_HR_data.csv"


# ============================================================
# PART A: Reading CSV
# ============================================================

# --- Basic read ---
df = pd.read_csv(DATA_PATH)
print(df.shape)         # (29, 10)
print(df.head())

# --- Key parameters ---

# header=     row number to use as column names (default 0 = first row)
# index_col=  column(s) to use as the row index
# usecols=    list of column names or indices to load (skip the rest)
# dtype=      dict of {column: dtype} to force types on load
# na_values=  list of extra strings to treat as NaN
# skiprows=   skip the first N rows
# nrows=      load only the first N data rows
# encoding=   'utf-8', 'latin-1', etc.
# sep=        delimiter character (default ',')

# Load only specific columns
df_slim = pd.read_csv(DATA_PATH, usecols=["Name", "Age", "Salary", "Department"])
print(df_slim.head())

# Force extra "missing" strings to NaN at load time
df_clean_nulls = pd.read_csv(
    DATA_PATH,
    na_values=["nan", " NAN ", "NAN", ""]   # treat these as NaN
)
print(df_clean_nulls["Age"].isna().sum())   # count missing ages


# ============================================================
# PART B: Quick file inspection
# ============================================================

print("\n--- shape ---")
print(df.shape)

print("\n--- dtypes ---")
print(df.dtypes)

print("\n--- info (non-null counts) ---")
df.info()

print("\n--- head ---")
print(df.head(5))

print("\n--- tail ---")
print(df.tail(3))

print("\n--- describe (numeric columns) ---")
print(df.describe())

print("\n--- describe (all columns, including text) ---")
print(df.describe(include="all"))

print("\n--- column names ---")
print(df.columns.tolist())

print("\n--- null counts per column ---")
print(df.isnull().sum())

print("\n--- sample 5 random rows ---")
print(df.sample(5, random_state=42))


# ============================================================
# PART C: Writing Data
# ============================================================

import os
os.makedirs("output", exist_ok=True)

# --- Write to CSV ---
df_slim.to_csv("output/slim_hr.csv", index=False)   # index=False avoids writing row numbers
print("Wrote output/slim_hr.csv")

# --- Append to an existing CSV ---
#     (read existing + concat + write back — pandas has no native append mode)
existing = pd.read_csv("output/slim_hr.csv")
new_rows = pd.DataFrame([
    {"Name": "Zara", "Age": 28, "Salary": 68000, "Department": "Marketing"},
])
combined = pd.concat([existing, new_rows], ignore_index=True)
combined.to_csv("output/slim_hr.csv", index=False)
print(f"Updated file now has {len(combined)} rows")


# --- Write to Excel ---
try:
    df_slim.to_excel("output/slim_hr.xlsx", index=False, sheet_name="Employees")
    print("Wrote output/slim_hr.xlsx")
except ImportError:
    print("Install openpyxl to write Excel files:  pip install openpyxl")


# --- Write to JSON ---
df_slim.head(5).to_json("output/sample.json", orient="records", indent=2)
print("Wrote output/sample.json")


# ============================================================
# PART D: Reading Excel and JSON
# ============================================================

if Path("output/slim_hr.xlsx").exists():
    df_excel = pd.read_excel("output/slim_hr.xlsx", sheet_name="Employees")
    print(df_excel.shape)

df_json = pd.read_json("output/sample.json")
print(df_json)


# ============================================================
# PART E: read_csv useful patterns
# ============================================================

# Parse dates on load
df_dates = pd.read_csv(DATA_PATH, parse_dates=["Joining Date"])
print(df_dates["Joining Date"].dtype)   # datetime64[ns] if format is unambiguous

# Rename columns on load via post-processing
df2 = pd.read_csv(DATA_PATH)
df2.columns = (
    df2.columns
       .str.strip()
       .str.lower()
       .str.replace(" ", "_")
)
print(df2.columns.tolist())
# ['name', 'age', 'salary', 'gender', 'department', 'position',
#  'joining_date', 'performance_score', 'email', 'phone_number']


# ============================================================
# EXERCISES
# ============================================================
# 1. Load messy_HR_data.csv with only the columns:
#    Name, Department, Salary, Performance Score.
#    Print how many rows have a missing Salary.
#
# 2. After loading, rename all columns to snake_case
#    (lowercase, spaces replaced with underscores).
#
# 3. Save the renamed DataFrame to output/hr_snake.csv
#    and verify it by reading it back and printing .head().
