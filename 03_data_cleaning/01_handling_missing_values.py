# ============================================================
# Tutorial 1: Handling Missing Values
# ============================================================
# Our HR dataset has several kinds of "missing":
#   - True NaN (numpy / pandas native)
#   - String "nan", " NAN "
#   - Empty strings ""
#   - Sentinel text like "thirty", "SIXTY THOUSAND"

import pandas as pd
import numpy as np

DATA_PATH = "../data/messy_HR_data.csv"

# Load and normalize column names
df = pd.read_csv(DATA_PATH)
df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")
print("Shape:", df.shape)
print(df.dtypes)
print()


# ============================================================
# PART A: Detecting Missing Values
# ============================================================

# isnull() / isna()  → True where value is NaN
print("--- Missing count per column ---")
print(df.isnull().sum())
print()

# Percentage missing
print("--- % missing per column ---")
print((df.isnull().mean() * 100).round(1))
print()

# Rows where ANY column is missing
rows_with_any_nan = df[df.isnull().any(axis=1)]
print(f"Rows with at least one missing value: {len(rows_with_any_nan)}")

# Rows where ALL values are present
complete = df[df.notnull().all(axis=1)]
print(f"Fully complete rows: {len(complete)}")


# ============================================================
# PART B: The problem — extra "missing" representations
# ============================================================

# The age column contains: NaN, "nan", "thirty" (text), floats stored as object
print("\n--- Unique age values (raw) ---")
print(df["age"].unique())
# [ ' grace ', nan, ' david ', ...] — wait, that's name!
# Let's look at age
print(df["age"].head(15))

# The salary column contains: numbers, " NAN ", "SIXTY THOUSAND"
print("\n--- Unique salary values ---")
print(df["salary"].unique())


# ============================================================
# PART C: Standardising NaN — make ALL missing → np.nan
# ============================================================

def to_nan(value, extra_strings=None):
    """
    Return np.nan if `value` is a recognised "missing" representation,
    otherwise return the original value.
    """
    if extra_strings is None:
        extra_strings = set()
    if pd.isna(value):
        return np.nan
    cleaned = str(value).strip().upper()
    if cleaned in {"NAN", "NULL", "NONE", "N/A", "NA", ""} | {s.upper() for s in extra_strings}:
        return np.nan
    return value

# Apply to the whole DataFrame
df = df.applymap(lambda v: to_nan(v))

print("\n--- Missing after standardising string NaNs ---")
print(df.isnull().sum())


# ============================================================
# PART D: Dropping missing values
# ============================================================

df_copy = df.copy()

# Drop rows with ANY missing value
df_dropped_any = df_copy.dropna()
print(f"\nRows remaining after dropna() with no threshold: {len(df_dropped_any)}")

# Drop rows where a SPECIFIC column is NaN
df_dropped_age = df_copy.dropna(subset=["age"])
print(f"Rows with non-null age: {len(df_dropped_age)}")

# Drop rows that are MOSTLY empty (thresh = min non-null values to keep a row)
df_thresh = df_copy.dropna(thresh=7)  # keep rows with at least 7 non-null columns
print(f"Rows with >= 7 non-null values: {len(df_thresh)}")

# Drop columns with more than 20% missing
threshold = 0.80  # keep column if at least 80% non-null
df_col_drop = df_copy.dropna(axis=1, thresh=int(threshold * len(df_copy)))
print(f"Columns after dropping high-missing cols: {df_col_drop.columns.tolist()}")


# ============================================================
# PART E: Filling missing values
# ============================================================

# --- Fill with a constant ---
df["phone_number"] = df["phone_number"].fillna("Unknown")
df["email"]        = df["email"].fillna("no-email@placeholder.com")

# --- Fill numeric with mean / median ---
# First we need to convert age and salary to numeric
df["age"]    = pd.to_numeric(df["age"],    errors="coerce")  # "thirty" → NaN
df["salary"] = pd.to_numeric(df["salary"], errors="coerce")  # "SIXTY THOUSAND" → NaN

# Fill remaining NaN ages with the median (robust to outliers)
median_age = df["age"].median()
df["age_filled"] = df["age"].fillna(median_age)
print(f"\nMedian age used for fill: {median_age}")
print(df[["age", "age_filled"]].head(10))

# Fill salaries with the department median (more accurate than overall median)
df["salary_filled"] = df.groupby("department")["salary"].transform(
    lambda s: s.fillna(s.median())
)
print("\nSalary filled per department:")
print(df[["name", "department", "salary", "salary_filled"]].head(10))

# --- Forward fill / back fill (for time-series or ordered data) ---
df_ff = df.copy()
df_ff["salary"] = df_ff["salary"].ffill()   # propagate last valid value forward
df_ff["salary"] = df_ff["salary"].bfill()   # then fill remaining NaN from next value


# ============================================================
# PART F: Visualising missingness (quick text summary)
# ============================================================

total = len(df)
print("\n--- Missingness Summary ---")
for col in df.columns:
    n_missing = df[col].isnull().sum()
    pct = n_missing / total * 100
    bar = "#" * int(pct / 5)
    print(f"  {col:<20} {n_missing:>3} missing ({pct:5.1f}%)  {bar}")


# ============================================================
# EXERCISES
# ============================================================
# 1. How many rows have BOTH age AND salary missing?
#    Hint: combine two boolean masks with &.
#
# 2. Fill missing 'performance_score' with "Unknown".
#    Verify: df["performance_score"].isnull().sum() should be 0.
#
# 3. For age, compare filling with the overall mean vs. the
#    department-level mean.  Which gives more sensible values?
