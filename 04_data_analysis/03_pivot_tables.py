# ============================================================
# Tutorial 3: Pivot Tables and Cross-tabulations
# ============================================================
# Pivot tables let you re-shape data so you can compare
# two (or more) categorical dimensions at a glance.

import pandas as pd
import numpy as np

try:
    df = pd.read_csv("../data/clean_HR_data.csv")
except FileNotFoundError:
    df = pd.read_csv("../data/messy_HR_data.csv")
    df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")
    df["salary"] = pd.to_numeric(df["salary"], errors="coerce")
    df["age"]    = pd.to_numeric(df["age"],    errors="coerce")
    df["name"]   = df["name"].str.strip().str.title()
    df["department"] = df["department"].str.strip().str.title()
    df["position"]   = df["position"].str.strip().str.title()
    df["gender"]     = df["gender"].str.strip().str.title()

print(df.head())
print(df.columns.tolist())


# ============================================================
# PART A: pd.pivot_table
# ============================================================
# Syntax:
#   pd.pivot_table(
#       data,
#       values  = column(s) to aggregate,
#       index   = row labels,
#       columns = column headers,
#       aggfunc = aggregation function(s),
#       fill_value = replace NaN in result,
#       margins = add row/column totals,
#   )

# --- Basic: mean salary by department ---
pt1 = pd.pivot_table(
    df,
    values="salary",
    index="department",
    aggfunc="mean"
).round(0)
print("\n--- Mean salary by department ---")
print(pt1)

# --- Cross two dimensions: department × gender ---
pt2 = pd.pivot_table(
    df,
    values="salary",
    index="department",
    columns="gender",
    aggfunc="mean",
    fill_value=0
).round(0)
print("\n--- Mean salary: dept × gender ---")
print(pt2)

# --- Count employees: department × performance ---
pt3 = pd.pivot_table(
    df,
    values="name",
    index="department",
    columns="performance_score",
    aggfunc="count",
    fill_value=0
)
print("\n--- Employee count: dept × performance ---")
print(pt3)

# --- Multiple aggregations ---
pt4 = pd.pivot_table(
    df,
    values="salary",
    index="department",
    aggfunc=["mean", "min", "max", "count"]
).round(0)
print("\n--- Salary summary by department ---")
print(pt4)

# --- Grand totals with margins ---
pt5 = pd.pivot_table(
    df,
    values="salary",
    index="department",
    columns="gender",
    aggfunc="mean",
    fill_value=0,
    margins=True,         # adds "All" row and column
    margins_name="Total"
).round(0)
print("\n--- Mean salary with totals ---")
print(pt5)


# ============================================================
# PART B: pd.crosstab — for frequency counts between categories
# ============================================================
# crosstab is a shortcut for counting combinations of two columns.

# Count employees per department × position
ct = pd.crosstab(df["department"], df["position"])
print("\n--- Crosstab: dept × position ---")
print(ct)

# Normalise to percentages (within each row)
ct_pct = pd.crosstab(df["department"], df["performance_score"], normalize="index").round(2)
print("\n--- % performance scores within each department ---")
print(ct_pct)

# Normalise across entire table
ct_total = pd.crosstab(df["department"], df["gender"], normalize="all").round(3)
print("\n--- Proportion of total headcount ---")
print(ct_total)

# With margins
ct_margins = pd.crosstab(df["department"], df["gender"], margins=True)
print("\n--- With row/col totals ---")
print(ct_margins)


# ============================================================
# PART C: Pivot vs. Stack/Unstack
# ============================================================

# Stack — move column labels into the row index (wide → long)
pt2_stacked = pt2.stack()
print("\n--- Stacked pivot (wide → long) ---")
print(pt2_stacked.head(10))

# Unstack — move innermost row index into columns (long → wide)
pt2_unstacked = pt2_stacked.unstack()
print("\n--- Unstacked back (long → wide) ---")
print(pt2_unstacked.round(0))


# ============================================================
# PART D: melt — reshape wide data to long format
# ============================================================
# Useful when you have one column per category and want one
# 'variable' column + one 'value' column.

# Create a wide summary first
wide = pd.pivot_table(
    df,
    values="salary",
    index="department",
    columns="gender",
    aggfunc="mean",
    fill_value=0
).round(0).reset_index()

print("\n--- Wide format ---")
print(wide)

# Melt to long
long = wide.melt(id_vars="department", var_name="gender", value_name="avg_salary")
print("\n--- Long (melted) format ---")
print(long.sort_values(["department", "gender"]))


# ============================================================
# EXERCISES
# ============================================================
# 1. Build a pivot table showing the MEDIAN age per department × position.
#    Fill NaN with 0.
#
# 2. Use crosstab to show the distribution of genders across departments.
#    Normalise by row (each department sums to 100%).
#
# 3. From the pivot table of mean salary (dept × gender),
#    which department has the largest salary gap between genders?
#    (Hint: add a column = |Male - Female|, then find the max.)
