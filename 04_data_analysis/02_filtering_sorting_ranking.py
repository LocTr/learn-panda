# ============================================================
# Tutorial 2: Filtering, Sorting, and Ranking
# ============================================================

import pandas as pd
import numpy as np

try:
    df = pd.read_csv("../data/clean_HR_data.csv")
except FileNotFoundError:
    df = pd.read_csv("../data/messy_HR_data.csv")
    df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")
    df["salary"] = pd.to_numeric(df["salary"], errors="coerce")
    df["age"]    = pd.to_numeric(df["age"],    errors="coerce")

print(df.head())


# ============================================================
# PART A: Advanced Filtering
# ============================================================

# --- Top N rows ---
top5_salary = df.nlargest(5, "salary")
print("\n--- Top 5 by salary ---")
print(top5_salary[["name", "department", "salary"]])

bottom5_salary = df.nsmallest(5, "salary")
print("\n--- Bottom 5 by salary ---")
print(bottom5_salary[["name", "department", "salary"]])

# --- nlargest per group ---
# Top 1 earner in each department
top_per_dept = (
    df.groupby("department", group_keys=False)
      .apply(lambda g: g.nlargest(1, "salary"))
      [["name", "department", "salary"]]
)
print("\n--- Highest earner per department ---")
print(top_per_dept.sort_values("department"))

# --- between() ---
df_copy = df.copy()
mid_range = df_copy[df_copy["salary"].between(55_000, 70_000)]
print(f"\nEmployees with salary 55k-70k: {len(mid_range)}")

# --- isin() with negation ---
non_manager_roles = df_copy[~df_copy["position"].isin(["Manager", "Director"])]
print(f"\nNon-leadership roles: {len(non_manager_roles)}")


# ============================================================
# PART B: Sorting
# ============================================================

# Multi-key sort: department A→Z, then salary high→low
sorted_df = df.sort_values(
    by=["department", "salary"],
    ascending=[True, False]
)
print("\n--- Sorted by dept then salary ---")
print(sorted_df[["name", "department", "salary"]].head(10))

# Sort by a custom key — e.g. alphabetical by first character of name
df["name_upper"] = df["name"].str.upper()
sorted_by_name = df.sort_values("name_upper").drop(columns=["name_upper"])
print(sorted_by_name[["name", "department"]].head(8))

# Sort by a category's order
perf_order = ["A", "B", "C", "D", "F", "Unknown"]
df["performance_score"] = pd.Categorical(
    df["performance_score"], categories=perf_order, ordered=True
)
best_first = df.sort_values("performance_score")
print("\n--- Sorted by performance (A first) ---")
print(best_first[["name", "performance_score", "salary"]].head(8))


# ============================================================
# PART C: Ranking
# ============================================================

# Rank salary overall (1 = lowest by default)
df["salary_rank"] = df["salary"].rank(ascending=False, method="min").astype(int)
print("\n--- Salary rank (1 = highest) ---")
print(df[["name", "salary", "salary_rank"]].sort_values("salary_rank").head(8))

# Rank methods:
#   'average'  — tied values get average rank
#   'min'      — tied values get the minimum rank (competition ranking)
#   'max'      — tied values get the maximum rank
#   'first'    — rank in order they appear
#   'dense'    — no gaps in rank after ties

# Percentile rank (0 to 1)
df["salary_pctile"] = df["salary"].rank(pct=True).round(2)
print(df[["name", "salary", "salary_pctile"]].sort_values("salary_pctile", ascending=False).head(8))

# Rank within each department group
df["dept_rank"] = (
    df.groupby("department")["salary"]
      .rank(ascending=False, method="min")
      .astype(int)
)
print("\n--- Salary rank within department ---")
print(
    df[["name", "department", "salary", "dept_rank"]]
      .sort_values(["department", "dept_rank"])
      .head(12)
)

# Flag top performers in each department (rank == 1)
top_in_dept = df[df["dept_rank"] == 1][["name", "department", "salary"]]
print("\n--- Top earner per department ---")
print(top_in_dept.sort_values("department"))


# ============================================================
# PART D: Cumulative Statistics
# ============================================================

# Running total of salary when sorted by department + salary
df_sorted = df.sort_values(["department", "salary"])
df_sorted["running_salary"] = df_sorted["salary"].cumsum().round(0)
print("\n--- Cumulative salary total ---")
print(df_sorted[["name", "department", "salary", "running_salary"]].head(10))

# Cumulative max — at each row, what is the highest salary seen so far?
df_sorted["max_so_far"] = df_sorted["salary"].cummax()
print(df_sorted[["salary", "max_so_far"]].head(10))


# ============================================================
# PART E: Window (rolling) functions — for ordered data
# ============================================================

# Sort by age then compute 3-row rolling average of salary
df_age = df.sort_values("age").reset_index(drop=True)
df_age["salary_rolling_avg"] = df_age["salary"].rolling(window=3, min_periods=1).mean().round(0)
print("\n--- Rolling 3-row average salary (sorted by age) ---")
print(df_age[["age", "salary", "salary_rolling_avg"]].head(10))


# ============================================================
# EXERCISES
# ============================================================
# 1. Find the top 2 earners in EACH position (use groupby + nlargest).
#
# 2. Add a column 'national_percentile' that shows what percentile
#    each employee's salary falls into (use rank(pct=True)).
#
# 3. Sort employees by performance_score (A first) then salary (high→low).
#    Print the top 5 columns: name, department, salary, performance_score.
