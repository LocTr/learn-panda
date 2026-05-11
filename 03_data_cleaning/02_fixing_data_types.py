# ============================================================
# Tutorial 2: Fixing Data Types
# ============================================================
# The messy HR dataset has:
#   - Age stored as object (because some values are "thirty")
#   - Salary stored as object (because some values are "SIXTY THOUSAND")
#   - Joining Date in 5 different formats
#   - Performance Score as single letters — could be a category

import pandas as pd
import numpy as np

DATA_PATH = "../data/messy_HR_data.csv"

df = pd.read_csv(DATA_PATH)
df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")

print("--- Original dtypes ---")
print(df.dtypes)
print()


# ============================================================
# PART A: Numeric Columns — Age and Salary
# ============================================================

# ----- Age -----
print("--- Raw age values ---")
print(df["age"].unique())
# mix of: floats, "thirty", "nan", NaN

# pd.to_numeric coerces anything that can't convert to NaN
df["age"] = pd.to_numeric(df["age"], errors="coerce")
print("\nAfter to_numeric:")
print(df["age"].dtype)          # float64
print(df["age"].isna().sum())   # count NaN (was "thirty", "nan", etc.)

# Cast to Int64 (nullable integer — handles NaN without becoming float)
# Note: use pd.Int64Dtype() or "Int64" (capital I) for nullable int
df["age"] = df["age"].astype("Int64")
print(df["age"].dtype)   # Int64  (not float64)
print(df["age"].head(10))

# ----- Salary -----
print("\n--- Raw salary values ---")
print(df["salary"].unique())
# mix of: numbers, "SIXTY THOUSAND", " NAN "

# First, map known word-number mappings
word_to_number = {
    "SIXTY THOUSAND":   60_000,
    "SEVENTY THOUSAND": 70_000,
    "EIGHTY THOUSAND":  80_000,
}

def parse_salary(value):
    if pd.isna(value):
        return np.nan
    cleaned = str(value).strip().upper()
    if cleaned in word_to_number:
        return float(word_to_number[cleaned])
    if cleaned in {"NAN", "NULL", "N/A", ""}:
        return np.nan
    try:
        return float(cleaned.replace(",", ""))  # handle "65,000" style too
    except ValueError:
        return np.nan

df["salary"] = df["salary"].apply(parse_salary)
print("\nAfter parsing salary:")
print(df["salary"].dtype)
print(df["salary"].head(15))
print(f"NaN count: {df['salary'].isna().sum()}")


# ============================================================
# PART B: Date Column — Joining Date
# ============================================================

print("\n--- Raw joining_date values ---")
print(df["joining_date"].unique())
# Formats present:
#   "April 5, 2018"   → long month name
#   "2020/02/20"      → ISO-ish with slashes
#   "01/15/2020"      → US format MM/DD/YYYY
#   "03-25-2019"      → MM-DD-YYYY with dashes
#   "2019.12.01"      → dots

# pd.to_datetime with infer_datetime_format=True handles many formats
# For truly mixed formats, dayfirst=False helps US dates
df["joining_date"] = pd.to_datetime(df["joining_date"], infer_datetime_format=True, errors="coerce")

print("\nAfter to_datetime:")
print(df["joining_date"].dtype)   # datetime64[ns]
print(df["joining_date"].head(10))
print(f"NaT (failed parse) count: {df['joining_date'].isna().sum()}")

# Extract date parts
df["join_year"]  = df["joining_date"].dt.year
df["join_month"] = df["joining_date"].dt.month
df["join_day"]   = df["joining_date"].dt.day

print(df[["joining_date", "join_year", "join_month", "join_day"]].head(8))

# Calculate tenure in days (from a reference date)
reference_date = pd.Timestamp("2024-01-01")
df["tenure_days"] = (reference_date - df["joining_date"]).dt.days
print(df[["name", "joining_date", "tenure_days"]].head(8))


# ============================================================
# PART C: Categorical Columns
# ============================================================

# Performance score: A, B, C, D, F  — good candidate for 'category' dtype
# This saves memory and enables ordered comparisons

print("\n--- Performance score values ---")
print(df["performance_score"].unique())

# Convert to ordered categorical
perf_order = pd.CategoricalDtype(
    categories=["F", "D", "C", "B", "A"],
    ordered=True
)
df["performance_score"] = df["performance_score"].astype(perf_order)
print(df["performance_score"].dtype)

# Now we can compare with < >
print(df[df["performance_score"] >= "B"][["name", "performance_score"]].head())

# Department and gender are also good candidates
df["department"]  = df["department"].astype("category")
df["gender"]      = df["gender"].astype("category")

print("\n--- Memory usage after categorising ---")
print(df.memory_usage(deep=True))


# ============================================================
# PART D: Boolean Columns
# ============================================================

# Derive a boolean "is_manager" column
df["is_manager"] = df["position"].str.strip().str.lower().isin(
    ["manager", "director"]
)
print(df[["name", "position", "is_manager"]].head(10))


# ============================================================
# PART E: Final dtype check
# ============================================================

print("\n--- Final dtypes ---")
print(df.dtypes)


# ============================================================
# EXERCISES
# ============================================================
# 1. What is the average salary AFTER fixing the dtype?
#    What about before (when it was object)?  Why does it fail?
#
# 2. Calculate how many years of tenure each employee has
#    (tenure_days / 365).  Round to 1 decimal place.
#
# 3. Convert the 'position' column to a category dtype.
#    Print the list of categories using .cat.categories.
