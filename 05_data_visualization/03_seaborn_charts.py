# ============================================================
# Tutorial 3: Seaborn — Statistical Visualisations
# ============================================================
# seaborn is built on top of matplotlib and makes beautiful
# statistical charts with very little code.
#
# Install:  pip install seaborn
#
# Categories of seaborn plots:
#   Relational  — scatterplot, lineplot
#   Distribution— histplot, kdeplot, ecdfplot, rugplot
#   Categorical — barplot, boxplot, violinplot, stripplot, swarmplot,
#                 countplot, pointplot
#   Matrix      — heatmap, clustermap
#   Regression  — regplot, lmplot, residplot

import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd
import numpy as np
import os

os.makedirs("output", exist_ok=True)

sns.set_theme(style="whitegrid", palette="Set2")   # global style

try:
    df = pd.read_csv("../data/clean_HR_data.csv")
except FileNotFoundError:
    df = pd.read_csv("../data/messy_HR_data.csv")
    df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")
    df["salary"] = pd.to_numeric(df["salary"], errors="coerce")
    df["age"]    = pd.to_numeric(df["age"],    errors="coerce")
    df["name"]   = df["name"].str.strip().str.title()
    df["department"] = df["department"].str.strip().str.title()
    df["gender"]     = df["gender"].str.strip().str.title()
    df["performance_score"] = df["performance_score"].str.strip()

print(df.head())


# ============================================================
# PART A: Categorical — barplot (with confidence intervals)
# ============================================================

fig, ax = plt.subplots(figsize=(9, 5))
sns.barplot(
    data=df,
    x="department",
    y="salary",
    estimator="mean",    # function to aggregate (default = mean)
    errorbar="sd",       # show standard deviation as error bar
    palette="Set2",
    ax=ax
)
ax.set_title("Average Salary by Department", fontsize=14)
ax.set_xlabel("Department")
ax.set_ylabel("Salary ($)")
ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda y, _: f"${y:,.0f}"))
ax.tick_params(axis="x", rotation=20)
plt.tight_layout()
plt.savefig("output/17_sns_barplot.png", dpi=150)
plt.show()


# ============================================================
# PART B: Countplot — frequency of a categorical variable
# ============================================================

fig, ax = plt.subplots(figsize=(9, 4))
sns.countplot(
    data=df,
    x="department",
    hue="gender",   # colour-code by gender
    palette="Set1",
    ax=ax
)
ax.set_title("Employee Count by Department and Gender")
ax.tick_params(axis="x", rotation=20)
plt.tight_layout()
plt.savefig("output/18_sns_countplot.png", dpi=150)
plt.show()


# ============================================================
# PART C: Boxplot — salary distribution per department
# ============================================================

fig, ax = plt.subplots(figsize=(10, 5))
dept_order = df.groupby("department")["salary"].median().sort_values().index.tolist()
sns.boxplot(
    data=df,
    x="department",
    y="salary",
    order=dept_order,
    palette="coolwarm",
    ax=ax
)
ax.set_title("Salary Distribution by Department")
ax.set_ylabel("Salary ($)")
ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda y, _: f"${y:,.0f}"))
ax.tick_params(axis="x", rotation=20)
plt.tight_layout()
plt.savefig("output/19_sns_boxplot.png", dpi=150)
plt.show()


# ============================================================
# PART D: Violin plot — combines box + KDE
# ============================================================

fig, ax = plt.subplots(figsize=(10, 5))
sns.violinplot(
    data=df,
    x="department",
    y="salary",
    order=dept_order,
    palette="muted",
    inner="quartile",   # show quartile lines inside violin
    ax=ax
)
ax.set_title("Salary Distribution (Violin) by Department")
ax.set_ylabel("Salary ($)")
ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda y, _: f"${y:,.0f}"))
ax.tick_params(axis="x", rotation=20)
plt.tight_layout()
plt.savefig("output/20_sns_violin.png", dpi=150)
plt.show()


# ============================================================
# PART E: Scatter plot with regression line — scatterplot + regplot
# ============================================================

fig, ax = plt.subplots(figsize=(8, 5))
sns.scatterplot(
    data=df, x="age", y="salary",
    hue="department", palette="Set2", s=70, alpha=0.8, ax=ax
)
# Add overall regression line
sns.regplot(
    data=df, x="age", y="salary",
    scatter=False,          # don't re-plot the dots
    color="black", line_kws={"linewidth": 1.5, "linestyle": "--"},
    ax=ax
)
ax.set_title("Age vs. Salary (with Trend Line)")
ax.set_ylabel("Salary ($)")
ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda y, _: f"${y:,.0f}"))
ax.legend(title="Department", bbox_to_anchor=(1.01, 1))
plt.tight_layout()
plt.savefig("output/21_sns_scatter_reg.png", dpi=150, bbox_inches="tight")
plt.show()


# ============================================================
# PART F: Heatmap — correlation matrix
# ============================================================

# Map performance to numeric
perf_map = {"A": 4, "B": 3, "C": 2, "D": 1, "F": 0}
df["perf_num"] = df["performance_score"].map(perf_map)

numeric_cols = ["salary", "age", "perf_num"]
if "tenure_years" in df.columns:
    numeric_cols.append("tenure_years")

corr = df[numeric_cols].corr().round(2)

fig, ax = plt.subplots(figsize=(6, 5))
sns.heatmap(
    corr,
    annot=True,     # show correlation values in cells
    fmt=".2f",
    cmap="coolwarm",
    center=0,
    vmin=-1, vmax=1,
    linewidths=0.5,
    ax=ax
)
ax.set_title("Correlation Matrix")
plt.tight_layout()
plt.savefig("output/22_heatmap_corr.png", dpi=150)
plt.show()


# ============================================================
# PART G: FacetGrid — same plot, split by a category
# ============================================================

g = sns.FacetGrid(df, col="department", col_wrap=3, height=3.5, sharey=True)
g.map(sns.histplot, "salary", bins=8, color="steelblue", kde=True)
g.set_titles("{col_name}")
g.set_axis_labels("Salary ($)", "Count")
g.figure.suptitle("Salary Distribution per Department", y=1.02, fontsize=14)
plt.tight_layout()
plt.savefig("output/23_facet_grid.png", dpi=150, bbox_inches="tight")
plt.show()


# ============================================================
# PART H: Pairplot — all numeric pairwise relationships
# ============================================================

pair_cols = [c for c in ["salary", "age", "perf_num", "tenure_years"] if c in df.columns]
pair_df   = df[pair_cols + ["department"]].dropna()

g = sns.pairplot(pair_df, hue="department", plot_kws={"alpha": 0.6}, corner=True)
g.figure.suptitle("Pairwise Relationships", y=1.01)
plt.tight_layout()
plt.savefig("output/24_pairplot.png", dpi=150, bbox_inches="tight")
plt.show()


# ============================================================
# EXERCISES
# ============================================================
# 1. Create a barplot of MEDIAN salary per position.
#    Sort positions from highest to lowest median salary.
#
# 2. Create a heatmap of the employee COUNT table (dept × performance score).
#    Use sns.heatmap on a pd.crosstab result.
#
# 3. Create a violin plot comparing salary distributions for
#    Male, Female, and Other genders.
#    Add individual data points using sns.stripplot on the same axes.
