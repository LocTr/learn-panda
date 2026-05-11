# ============================================================
# Tutorial 2: Pandas Built-in Plotting
# ============================================================
# Every pandas Series and DataFrame has a .plot accessor
# that wraps matplotlib — great for quick exploration.
#
# df.plot(kind="bar")     bar chart
# df.plot(kind="barh")    horizontal bar
# df.plot(kind="line")    line chart
# df.plot(kind="hist")    histogram
# df.plot(kind="box")     box plot
# df.plot(kind="scatter") scatter plot
# df.plot(kind="pie")     pie chart
# df.plot(kind="area")    area chart
# df.plot(kind="kde")     kernel density estimate

import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
import os

os.makedirs("output", exist_ok=True)

try:
    df = pd.read_csv("../data/clean_HR_data.csv")
except FileNotFoundError:
    df = pd.read_csv("../data/messy_HR_data.csv")
    df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")
    df["salary"] = pd.to_numeric(df["salary"], errors="coerce")
    df["age"]    = pd.to_numeric(df["age"],    errors="coerce")
    df["department"] = df["department"].str.strip().str.title()

print(df.head())


# ============================================================
# PART A: Series .plot()
# ============================================================

dept_salary = df.groupby("department")["salary"].mean().sort_values()

# Horizontal bar chart from a Series
ax = dept_salary.plot(
    kind="barh",
    figsize=(9, 5),
    color="steelblue",
    title="Average Salary by Department"
)
ax.set_xlabel("Average Salary ($)")
ax.xaxis.set_major_formatter(plt.FuncFormatter(lambda x, _: f"${x:,.0f}"))
plt.tight_layout()
plt.savefig("output/08_pandas_barh.png", dpi=150)
plt.show()


# ============================================================
# PART B: DataFrame .plot()
# ============================================================

# Group into wide table: dept × position → mean salary
wide = (
    df.groupby(["department", "position"])["salary"]
      .mean()
      .unstack(fill_value=0)
      .round(0)
)

# Grouped bar chart
ax = wide.plot(
    kind="bar",
    figsize=(12, 5),
    colormap="Set2",
    title="Avg Salary by Department and Position"
)
ax.set_xlabel("Department")
ax.set_ylabel("Salary ($)")
ax.tick_params(axis="x", rotation=30)
ax.legend(title="Position", bbox_to_anchor=(1.01, 1))
plt.tight_layout()
plt.savefig("output/09_grouped_bar.png", dpi=150, bbox_inches="tight")
plt.show()


# ============================================================
# PART C: Line chart
# ============================================================

# Simulate monthly salary budget (just to show line plots)
monthly = pd.DataFrame({
    "HR":        [50_000, 51_000, 52_000, 50_500, 53_000, 54_000],
    "Finance":   [70_000, 71_000, 73_000, 72_000, 74_000, 75_000],
    "IT":        [80_000, 82_000, 81_000, 83_000, 85_000, 87_000],
}, index=pd.date_range("2024-01", periods=6, freq="MS"))

ax = monthly.plot(
    kind="line",
    figsize=(10, 4),
    marker="o",
    linewidth=2,
    title="Monthly Salary Budget by Department"
)
ax.set_ylabel("Budget ($)")
ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda y, _: f"${y:,.0f}"))
plt.tight_layout()
plt.savefig("output/10_line_budget.png", dpi=150)
plt.show()


# ============================================================
# PART D: Histogram
# ============================================================

ax = df["salary"].plot(
    kind="hist",
    bins=10,
    figsize=(8, 4),
    color="coral",
    edgecolor="white",
    title="Salary Distribution"
)
ax.set_xlabel("Salary ($)")
ax.xaxis.set_major_formatter(plt.FuncFormatter(lambda x, _: f"${x:,.0f}"))
plt.tight_layout()
plt.savefig("output/11_hist_salary.png", dpi=150)
plt.show()

# Overlapping histogram — multiple columns at once
df[["salary", "salary"]].rename(columns={"salary": "Original"}).plot(
    kind="hist",
    alpha=0.5,
    bins=10,
    figsize=(8, 4),
    title="Overlapping Histograms"
)
plt.tight_layout()
plt.savefig("output/12_overlap_hist.png", dpi=150)
plt.show()


# ============================================================
# PART E: Box plot
# ============================================================

# Box plot shows: median, quartiles, and outliers
dept_order = df.groupby("department")["salary"].median().sort_values().index.tolist()
df_box = df.set_index("department")[["salary"]]

# Create a dict {dept: salaries} for manual box plot
groups = {d: df[df["department"] == d]["salary"].dropna().values for d in dept_order}

fig, ax = plt.subplots(figsize=(10, 5))
ax.boxplot(groups.values(), labels=groups.keys(), patch_artist=True,
           medianprops=dict(color="red", linewidth=2))
ax.set_title("Salary Distribution by Department (Box Plot)")
ax.set_ylabel("Salary ($)")
ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda y, _: f"${y:,.0f}"))
ax.tick_params(axis="x", rotation=20)
plt.tight_layout()
plt.savefig("output/13_boxplot.png", dpi=150)
plt.show()


# ============================================================
# PART F: Scatter plot
# ============================================================

ax = df.plot(
    kind="scatter",
    x="age",
    y="salary",
    figsize=(8, 5),
    alpha=0.6,
    s=60,
    c="teal",
    title="Age vs. Salary"
)
ax.set_xlabel("Age")
ax.set_ylabel("Salary ($)")
ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda y, _: f"${y:,.0f}"))
plt.tight_layout()
plt.savefig("output/14_scatter_age_salary.png", dpi=150)
plt.show()


# ============================================================
# PART G: Area chart — stacked over time
# ============================================================

ax = monthly.plot(
    kind="area",
    figsize=(10, 4),
    alpha=0.6,
    title="Stacked Budget by Department Over Time"
)
ax.set_ylabel("Budget ($)")
ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda y, _: f"${y/1000:.0f}k"))
plt.tight_layout()
plt.savefig("output/15_area_budget.png", dpi=150)
plt.show()


# ============================================================
# PART H: KDE — Kernel Density Estimate (smooth histogram)
# ============================================================

ax = df["salary"].plot(
    kind="kde",
    figsize=(8, 4),
    linewidth=2,
    color="darkblue",
    title="Salary Density"
)
ax.set_xlabel("Salary ($)")
ax.xaxis.set_major_formatter(plt.FuncFormatter(lambda x, _: f"${x:,.0f}"))
plt.tight_layout()
plt.savefig("output/16_kde_salary.png", dpi=150)
plt.show()


# ============================================================
# EXERCISES
# ============================================================
# 1. Plot a grouped bar chart of EMPLOYEE COUNT by department × gender.
#    (group and unstack, then .plot(kind="bar"))
#
# 2. Create a horizontal bar chart of the total salary spend per department.
#    Sort bars from highest to lowest.
#
# 3. Use .plot(kind="kde") to compare salary distributions between
#    'A' and 'B' performers on the same axes.
