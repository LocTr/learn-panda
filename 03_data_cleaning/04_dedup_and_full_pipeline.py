# ============================================================
# Tutorial 4: Duplicates and the Full Cleaning Pipeline
# ============================================================
# Bring together everything from tutorials 1-3 into a single
# reusable pipeline that produces a clean DataFrame.

import pandas as pd
import numpy as np
import os

DATA_PATH = "../data/messy_HR_data.csv"
OUT_PATH  = "../data/clean_HR_data.csv"


# ============================================================
# PART A: Detecting and Removing Duplicates
# ============================================================

df = pd.read_csv(DATA_PATH)
df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")

print(f"Rows before dedup: {len(df)}")

# duplicated() returns True for every row that is an exact duplicate
print(df.duplicated().sum())               # count fully duplicate rows
print(df.duplicated(keep="first").sum())   # same result

# Keep the first occurrence, drop the rest
df = df.drop_duplicates(keep="first")
print(f"Rows after dropping full duplicates: {len(df)}")

# Near-duplicates: same name + department, different other fields
# Check how many rows share (name, department)
dup_mask = df.duplicated(subset=["name", "department"], keep=False)
print("\n--- Rows with duplicate (name, department) ---")
print(df[dup_mask].sort_values(["name", "department"])[["name", "department", "salary", "age"]])

# Strategy: keep row with the highest salary (most authoritative)
df = df.sort_values("salary", ascending=False)
df = df.drop_duplicates(subset=["name", "department"], keep="first")
print(f"\nRows after deduplication by (name, dept): {len(df)}")


# ============================================================
# PART B: Full Cleaning Pipeline
# ============================================================

def clean_hr_data(path: str) -> pd.DataFrame:
    """
    Load and clean the messy HR dataset.
    Returns a clean DataFrame.
    """

    # --- Load ---
    df = pd.read_csv(path)

    # --- 1. Standardise column names ---
    df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")

    # --- 2. String columns: strip whitespace + title-case ---
    str_cols = ["name", "department", "position", "gender"]
    for col in str_cols:
        df[col] = df[col].str.strip().str.title()

    # --- 3. Standardise all "missing" representations to NaN ---
    MISSING_STRINGS = {"nan", "null", "none", "n/a", "na", " nan ", "nan ", " nan"}
    def to_nan(v):
        if pd.isna(v):
            return np.nan
        if str(v).strip().lower() in MISSING_STRINGS:
            return np.nan
        return v

    df = df.applymap(to_nan)

    # --- 4. Parse salary (handles "SIXTY THOUSAND" and numbers) ---
    word_map = {
        "sixty thousand":   60_000,
        "seventy thousand": 70_000,
        "eighty thousand":  80_000,
    }

    def parse_salary(v):
        if pd.isna(v):
            return np.nan
        s = str(v).strip().lower()
        if s in word_map:
            return float(word_map[s])
        try:
            return float(s.replace(",", ""))
        except ValueError:
            return np.nan

    df["salary"] = df["salary"].apply(parse_salary)

    # --- 5. Parse age (coerce non-numeric like "thirty" to NaN) ---
    df["age"] = pd.to_numeric(df["age"], errors="coerce")

    # --- 6. Parse joining_date ---
    df["joining_date"] = pd.to_datetime(
        df["joining_date"], infer_datetime_format=True, errors="coerce"
    )

    # --- 7. Fill missing values ---
    # Age → median
    df["age"] = df["age"].fillna(df["age"].median())
    df["age"] = df["age"].round(0).astype("Int64")

    # Salary → department median
    df["salary"] = df.groupby("department")["salary"].transform(
        lambda s: s.fillna(s.median())
    )

    # Performance score → "Unknown"
    df["performance_score"] = df["performance_score"].fillna("Unknown")

    # Contact columns → placeholder
    df["email"]        = df["email"].fillna("no-email@placeholder.com")
    df["phone_number"] = df["phone_number"].fillna("000-000-0000")

    # --- 8. Remove duplicates (keep highest salary per name+dept) ---
    df = df.sort_values("salary", ascending=False)
    df = df.drop_duplicates(subset=["name", "department"], keep="first")
    df = df.reset_index(drop=True)

    # --- 9. Derived columns ---
    df["salary_monthly"] = (df["salary"] / 12).round(2)

    reference = pd.Timestamp("2024-01-01")
    df["tenure_years"] = ((reference - df["joining_date"]).dt.days / 365).round(1)

    perf_map = {"A": 4, "B": 3, "C": 2, "D": 1, "F": 0, "Unknown": -1}
    df["perf_numeric"] = df["performance_score"].map(perf_map)

    # --- 10. Cast to correct dtypes ---
    df["department"]       = df["department"].astype("category")
    df["position"]         = df["position"].astype("category")
    df["gender"]           = df["gender"].astype("category")
    df["performance_score"] = df["performance_score"].astype("category")

    return df


# ============================================================
# Run the pipeline
# ============================================================

clean_df = clean_hr_data(DATA_PATH)

print("=" * 60)
print(f"Clean dataset: {clean_df.shape[0]} rows × {clean_df.shape[1]} cols")
print("=" * 60)

print("\n--- dtypes ---")
print(clean_df.dtypes)

print("\n--- Missing values ---")
print(clean_df.isnull().sum())

print("\n--- Sample rows ---")
print(clean_df[["name", "department", "salary", "age", "performance_score"]].to_string())

print("\n--- Numeric summary ---")
print(clean_df[["salary", "age", "tenure_years"]].describe().round(1))

# Save clean data for use in later tutorials
os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
clean_df.to_csv(OUT_PATH, index=False)
print(f"\nClean data saved to: {OUT_PATH}")


# ============================================================
# EXERCISES
# ============================================================
# 1. Add a step to the pipeline that validates email addresses
#    (must contain '@' and '.'). Flag invalid ones in a new column.
#
# 2. Add a step that standardises gender values to full words:
#    "M" → "Male", "F" → "Female", "O" → "Other".
#
# 3. After running the pipeline, print a data quality report:
#    - Total rows
#    - Rows with tenure_years > 5
#    - Percentage of A/B performers
