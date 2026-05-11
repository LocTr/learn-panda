# ============================================================
# Tutorial 4: Basic Operations — sorting, adding columns, apply
# ============================================================

import pandas as pd
import numpy as np

DATA_PATH = "../data/messy_HR_data.csv"
df = pd.read_csv(DATA_PATH)
df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")

# Convert salary to numeric for arithmetic (non-numeric become NaN)
df["salary"] = pd.to_numeric(df["salary"], errors="coerce")
df["age"]    = pd.to_numeric(df["age"],    errors="coerce")


# ============================================================
# PART A: Sorting
# ============================================================

# Sort by a single column (ascending by default)
df_sorted = df.sort_values("salary")
print(df_sorted[["name", "department", "salary"]].head())

# Sort descending
df_sorted_desc = df.sort_values("salary", ascending=False)
print(df_sorted_desc[["name", "department", "salary"]].head())

# Sort by multiple columns
df_multi = df.sort_values(["department", "salary"], ascending=[True, False])
print(df_multi[["name", "department", "salary"]].head(10))

# NaN values go to the bottom by default
df.sort_values("salary", na_position="last", inplace=False)

# Sort by index
df.sort_index(inplace=False)


# ============================================================
# PART B: Adding and Modifying Columns
# ============================================================

# Direct assignment
df["salary_monthly"] = df["salary"] / 12
print(df[["name", "salary", "salary_monthly"]].head())

# Conditional column with np.where(condition, value_if_true, value_if_false)
df["salary_tier"] = np.where(df["salary"] >= 65_000, "High", "Low")
print(df[["name", "salary", "salary_tier"]].head(8))

# Multi-tier classification with pd.cut (bin into ranges)
df["salary_band"] = pd.cut(
    df["salary"],
    bins=[0, 50_000, 65_000, 75_000, 200_000],
    labels=["Entry", "Mid", "Senior", "Executive"],
    right=True
)
print(df[["name", "salary", "salary_band"]].head(10))

# Map performance scores to numeric values
perf_map = {"A": 4, "B": 3, "C": 2, "D": 1, "F": 0}
df["perf_numeric"] = df["performance_score"].map(perf_map)
print(df[["name", "performance_score", "perf_numeric"]].head())


# ============================================================
# PART C: apply() — run a custom function on every row or column
# ============================================================

# apply on a Series (column)
def classify_age(age):
    if pd.isna(age):
        return "Unknown"
    elif age < 30:
        return "Junior"
    elif age < 45:
        return "Mid"
    else:
        return "Senior"

df["age_group"] = df["age"].apply(classify_age)
print(df[["name", "age", "age_group"]].head(8))

# apply on a DataFrame row (axis=1)
def compute_bonus(row):
    """10% bonus for high performers, 5% for mid performers."""
    if row["performance_score"] == "A":
        return row["salary"] * 0.10 if pd.notna(row["salary"]) else 0
    elif row["performance_score"] == "B":
        return row["salary"] * 0.05 if pd.notna(row["salary"]) else 0
    return 0

df["bonus"] = df.apply(compute_bonus, axis=1)
print(df[["name", "performance_score", "salary", "bonus"]].head(10))

# apply with a lambda (for simple transformations)
df["name_clean"] = df["name"].apply(lambda x: str(x).strip().title())
print(df[["name", "name_clean"]].head(5))


# ============================================================
# PART D: String Operations with .str accessor
# ============================================================

# .str gives vectorised string methods — no need to loop!
df["name_clean"] = df["name"].str.strip().str.title()
df["department_clean"] = df["department"].str.strip().str.title()

print(df["name_clean"].head())
print(df["department_clean"].unique())

# Check for patterns
df["has_email"] = df["email"].str.contains("@", na=False)
print(df["has_email"].value_counts())

# Extract domain from email
df["email_domain"] = df["email"].str.extract(r"@(.+)$")
print(df[["email", "email_domain"]].head(8))

# Replace substring
df["phone_clean"] = df["phone_number"].str.replace("-", "", regex=False)
print(df[["phone_number", "phone_clean"]].head(5))


# ============================================================
# PART E: Arithmetic on columns
# ============================================================

# Element-wise arithmetic
df["salary_plus_bonus"] = df["salary"].fillna(0) + df["bonus"]
print(df[["name", "salary", "bonus", "salary_plus_bonus"]].head(5))

# Summary statistics on a column
print(df["salary"].mean())
print(df["salary"].median())
print(df["salary"].std())
print(df["salary"].quantile([0.25, 0.5, 0.75]))

# Absolute, round, cumulative sum
print(df["salary"].abs().head())
print(df["salary"].round(-3).head())   # round to nearest 1000
print(df["salary"].cumsum().head())    # running total


# ============================================================
# PART F: Counting values
# ============================================================

print(df["department"].value_counts())
print(df["performance_score"].value_counts(normalize=True).round(2))  # as proportions


# ============================================================
# EXERCISES
# ============================================================
# 1. Sort df by 'department' (A→Z) then by 'salary' (high→low).
#    Print the top 5 rows showing name, department, salary.
#
# 2. Add a column 'experience_label' using pd.cut on age with bins:
#    0-25 → "Early Career", 26-35 → "Growing", 36-50 → "Experienced"
#
# 3. Use .apply() to create a column 'short_dept' that returns
#    only the first 3 characters of the department name (uppercase).
