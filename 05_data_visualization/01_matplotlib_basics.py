# ============================================================
# Tutorial 1: Matplotlib Basics
# ============================================================
# matplotlib is the foundation of Python plotting.
# Most other libraries (pandas, seaborn) build on top of it.
#
# Install:  pip install matplotlib
#
# Key concepts:
#   Figure  — the overall window / canvas
#   Axes    — a single plot within the figure (has x-axis, y-axis, title)
#   Artist  — every element on a plot (lines, patches, text, …)

import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import numpy as np
import pandas as pd
import os

os.makedirs("output", exist_ok=True)

try:
    df = pd.read_csv("../data/clean_HR_data.csv")
except FileNotFoundError:
    df = pd.read_csv("../data/messy_HR_data.csv")
    df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")
    df["salary"] = pd.to_numeric(df["salary"], errors="coerce")
    df["age"]    = pd.to_numeric(df["age"],    errors="coerce")
    df["name"]   = df["name"].str.strip().str.title()
    df["department"] = df["department"].str.strip().str.title()

print(df.shape)


# ============================================================
# PART A: The Figure / Axes approach (recommended)
# ============================================================

# plt.subplots() returns (fig, ax) — always use this style
fig, ax = plt.subplots(figsize=(8, 5))  # width=8, height=5 inches

# Plot something on the axes
departments = df.groupby("department")["salary"].mean().sort_values()
ax.barh(departments.index, departments.values, color="steelblue")

# Labels and formatting
ax.set_xlabel("Average Salary ($)", fontsize=12)
ax.set_ylabel("Department",         fontsize=12)
ax.set_title("Average Salary by Department", fontsize=14, fontweight="bold")

# Format x-axis numbers with thousands separator
ax.xaxis.set_major_formatter(plt.FuncFormatter(lambda x, _: f"${x:,.0f}"))

# Add value labels to bars
for bar in ax.patches:
    ax.text(
        bar.get_width() + 500,
        bar.get_y() + bar.get_height() / 2,
        f"${bar.get_width():,.0f}",
        va="center", fontsize=9
    )

plt.tight_layout()
plt.savefig("output/01_bar_avg_salary.png", dpi=150)
plt.show()
print("Saved: output/01_bar_avg_salary.png")


# ============================================================
# PART B: Multiple plots on one figure (subplots)
# ============================================================

fig, axes = plt.subplots(1, 2, figsize=(14, 5))

# Left plot — bar chart
dept_count = df.groupby("department").size().sort_values(ascending=False)
axes[0].bar(dept_count.index, dept_count.values, color="coral")
axes[0].set_title("Headcount by Department")
axes[0].set_xlabel("Department")
axes[0].set_ylabel("Count")
axes[0].tick_params(axis="x", rotation=30)

# Right plot — horizontal bar
dept_salary = df.groupby("department")["salary"].mean().sort_values()
axes[1].barh(dept_salary.index, dept_salary.values, color="teal")
axes[1].set_title("Avg Salary by Department")
axes[1].set_xlabel("Avg Salary ($)")
axes[1].xaxis.set_major_formatter(plt.FuncFormatter(lambda x, _: f"${x/1000:.0f}k"))

plt.suptitle("HR Dashboard", fontsize=16, fontweight="bold")
plt.tight_layout()
plt.savefig("output/02_subplots.png", dpi=150)
plt.show()


# ============================================================
# PART C: Line chart
# ============================================================

# Simulate salary trend over years of tenure
if "tenure_years" in df.columns:
    tenure_salary = df.groupby("tenure_years")["salary"].mean().reset_index()
    fig, ax = plt.subplots(figsize=(9, 4))
    ax.plot(tenure_salary["tenure_years"], tenure_salary["salary"],
            marker="o", linewidth=2, color="navy")
    ax.fill_between(tenure_salary["tenure_years"], tenure_salary["salary"],
                    alpha=0.15, color="navy")
    ax.set_title("Average Salary vs. Tenure")
    ax.set_xlabel("Tenure (years)")
    ax.set_ylabel("Avg Salary ($)")
    ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda y, _: f"${y:,.0f}"))
    plt.tight_layout()
    plt.savefig("output/03_line_tenure.png", dpi=150)
    plt.show()


# ============================================================
# PART D: Scatter plot
# ============================================================

fig, ax = plt.subplots(figsize=(8, 5))

# Color-code by department using a color map
depts = df["department"].unique()
colors = plt.cm.Set2(np.linspace(0, 1, len(depts)))
dept_color = {d: c for d, c in zip(depts, colors)}

for dept in depts:
    subset = df[df["department"] == dept]
    ax.scatter(
        subset["age"],
        subset["salary"],
        label=dept,
        color=dept_color[dept],
        s=60, alpha=0.75
    )

ax.set_title("Age vs. Salary by Department")
ax.set_xlabel("Age")
ax.set_ylabel("Salary ($)")
ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda y, _: f"${y:,.0f}"))
ax.legend(title="Department", bbox_to_anchor=(1.01, 1), loc="upper left")
plt.tight_layout()
plt.savefig("output/04_scatter.png", dpi=150, bbox_inches="tight")
plt.show()


# ============================================================
# PART E: Histogram
# ============================================================

fig, ax = plt.subplots(figsize=(8, 4))
ax.hist(df["salary"].dropna(), bins=10, color="mediumpurple", edgecolor="white", linewidth=0.8)
ax.axvline(df["salary"].mean(),   color="red",    linestyle="--", label=f"Mean ${df['salary'].mean():,.0f}")
ax.axvline(df["salary"].median(), color="orange", linestyle="--", label=f"Median ${df['salary'].median():,.0f}")
ax.set_title("Salary Distribution")
ax.set_xlabel("Salary ($)")
ax.set_ylabel("Frequency")
ax.xaxis.set_major_formatter(plt.FuncFormatter(lambda x, _: f"${x/1000:.0f}k"))
ax.legend()
plt.tight_layout()
plt.savefig("output/05_histogram.png", dpi=150)
plt.show()


# ============================================================
# PART F: Pie chart (use sparingly — bar charts are usually clearer)
# ============================================================

perf_counts = df["performance_score"].value_counts()
perf_order  = ["A", "B", "C", "D", "F", "Unknown"]
perf_counts = perf_counts.reindex([p for p in perf_order if p in perf_counts.index])

fig, ax = plt.subplots(figsize=(7, 7))
wedges, texts, autotexts = ax.pie(
    perf_counts.values,
    labels=perf_counts.index,
    autopct="%1.0f%%",
    startangle=90,
    colors=plt.cm.RdYlGn(np.linspace(0.2, 0.9, len(perf_counts)))
)
ax.set_title("Performance Score Distribution")
plt.tight_layout()
plt.savefig("output/06_pie.png", dpi=150)
plt.show()


# ============================================================
# PART G: Customising style
# ============================================================

# Available styles
# print(plt.style.available)

plt.style.use("seaborn-v0_8-whitegrid")   # clean white background

fig, ax = plt.subplots(figsize=(9, 4))
dept_salary = df.groupby("department")["salary"].mean().sort_values(ascending=False)
bars = ax.bar(dept_salary.index, dept_salary.values,
              color=plt.cm.viridis(np.linspace(0.2, 0.8, len(dept_salary))))
ax.set_title("Avg Salary by Department", fontsize=14)
ax.set_ylabel("Salary ($)")
ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda y, _: f"${y:,.0f}"))
ax.tick_params(axis="x", rotation=20)
plt.tight_layout()
plt.savefig("output/07_styled_bar.png", dpi=150)
plt.show()

plt.style.use("default")   # reset to default


# ============================================================
# EXERCISES
# ============================================================
# 1. Create a vertical bar chart of MEDIAN salary by department.
#    Add horizontal dashed line at the overall median salary.
#
# 2. Create a scatter plot of age vs. salary, colour-coded by
#    performance score (A=green, B=blue, C=yellow, D/F=red).
#
# 3. Create a 2x2 figure (4 subplots) showing salary distribution
#    histograms for each of the top 4 departments by headcount.
