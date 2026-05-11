# Learn Python & Pandas — Tutorial Guide

A hands-on learning path from Python basics to data visualisation,
using a realistic messy HR dataset (`data/messy_HR_data.csv`).

## Setup

```bash
pip install pandas numpy matplotlib seaborn openpyxl
```

---

## Learning Path

Work through the folders **in order**. Each file is self-contained and
runnable with `python <filename>.py` from inside its folder.

---

### 01 — Python Fundamentals

| File | Topics |
|------|--------|
| `01_variables_and_data_types.py` | int, float, str, bool, None · type conversion · f-strings · string methods |
| `02_control_flow.py` | if/elif/else · for loops · while · break/continue · list comprehensions |
| `03_functions.py` | def · parameters · defaults · *args · **kwargs · lambda · scope · docstrings |
| `04_lists_dicts_tuples_sets.py` | list/dict/tuple/set operations · comprehensions · namedtuple · when to use each |
| `05_error_handling_and_file_io.py` | try/except/finally · raise · reading/writing txt & csv · pathlib |

---

### 02 — Pandas Fundamentals

| File | Topics |
|------|--------|
| `01_series_and_dataframes.py` | Series · DataFrame creation · shape · dtypes · head/tail · info · describe |
| `02_reading_and_writing_data.py` | read_csv · key parameters · to_csv · to_excel · to_json · column renaming |
| `03_indexing_and_selection.py` | [] · .loc · .iloc · boolean masks · isin · between · .query() |
| `04_basic_operations.py` | sorting · adding/modifying columns · np.where · pd.cut · apply · .str accessor |

---

### 03 — Data Cleaning & Transformation

Uses `data/messy_HR_data.csv` — a dataset full of real-world mess.

| File | Topics |
|------|--------|
| `01_handling_missing_values.py` | isnull · dropna · fillna · group-level fill · missingness report |
| `02_fixing_data_types.py` | to_numeric · to_datetime · Int64 · CategoricalDtype · word→number parsing |
| `03_string_cleaning.py` | .str methods · email validation · phone normalisation · str.extract() |
| `04_dedup_and_full_pipeline.py` | duplicated · drop_duplicates · **complete reusable cleaning function** |

> After running `04_dedup_and_full_pipeline.py`, a clean file is saved to
> `data/clean_HR_data.csv` for use in later tutorials.

---

### 04 — Data Analysis & Aggregation

| File | Topics |
|------|--------|
| `01_groupby_and_aggregation.py` | groupby · agg · multi-column groupby · transform · filter · named agg |
| `02_filtering_sorting_ranking.py` | nlargest/nsmallest · top-N per group · rank · percentile · cumsum · rolling |
| `03_pivot_tables.py` | pivot_table · crosstab · stack/unstack · melt (wide ↔ long) |
| `04_merging_and_joining.py` | merge (inner/left/right/outer) · concat (vertical/horizontal) · multi-table joins |

---

### 05 — Data Visualisation

| File | Topics |
|------|--------|
| `01_matplotlib_basics.py` | Figure/Axes · bar · scatter · histogram · pie · subplots · styling · savefig |
| `02_pandas_plotting.py` | .plot() accessor · barh · line · hist · box · area · kde |
| `03_seaborn_charts.py` | barplot · countplot · boxplot · violin · regplot · heatmap · FacetGrid · pairplot |

All charts are saved to `05_data_visualization/output/`.

---

## Dataset

`data/messy_HR_data.csv` — 29-row HR dataset intentionally containing:
- Names with leading/trailing whitespace
- Ages as numbers, `"nan"`, and text like `"thirty"`
- Salaries as numbers and text like `"SIXTY THOUSAND"`
- Joining dates in 5 different formats
- Missing emails and phone numbers
- Duplicate rows

This mirrors real-world data quality challenges.

---

## Quick Reference

```python
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Load & inspect
df = pd.read_csv("data/messy_HR_data.csv")
df.info()
df.describe()
df.isnull().sum()

# Clean & analyse
df["salary"] = pd.to_numeric(df["salary"], errors="coerce")
df.groupby("department")["salary"].mean()

# Visualise
df["salary"].plot(kind="hist")
plt.show()
```
