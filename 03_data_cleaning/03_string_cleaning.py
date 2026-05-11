# ============================================================
# Tutorial 3: String Cleaning
# ============================================================
# The HR dataset has strings with:
#   - Leading/trailing whitespace in names
#   - Inconsistent casing
#   - Email addresses that need validation
#   - Phone numbers in multiple formats

import pandas as pd
import re

DATA_PATH = "../data/messy_HR_data.csv"

df = pd.read_csv(DATA_PATH)
df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")


# ============================================================
# PART A: pandas .str accessor
# ============================================================
# .str exposes all Python string methods as vectorised operations.
# Chain them just like regular string methods.

# ----- strip whitespace -----
print("Before:", df["name"].head().tolist())
df["name"]       = df["name"].str.strip()
df["department"] = df["department"].str.strip()
df["position"]   = df["position"].str.strip()
df["gender"]     = df["gender"].str.strip()
print("After: ", df["name"].head().tolist())

# ----- case normalisation -----
df["name"]       = df["name"].str.title()      # "alice" → "Alice"
df["department"] = df["department"].str.title()
df["position"]   = df["position"].str.title()
df["gender"]     = df["gender"].str.title()

print(df["name"].unique())
print(df["department"].unique())

# ----- replace substrings -----
# Standardise gender labels
df["gender"] = df["gender"].str.replace("Male",   "M", regex=False)
df["gender"] = df["gender"].str.replace("Female", "F", regex=False)
df["gender"] = df["gender"].str.replace("Other",  "O", regex=False)
print(df["gender"].unique())   # ['M', 'F', 'O']

# ----- split -----
# If a name column contained "Last, First" we could split it:
test = pd.Series(["Smith, Alice", "Doe, Bob", "Jones, Carol"])
split_df = test.str.split(", ", expand=True)
split_df.columns = ["last_name", "first_name"]
print(split_df)


# ============================================================
# PART B: Cleaning Email Addresses
# ============================================================

print("\n--- Raw email values ---")
print(df["email"].unique())
# Contains: "nan", "", valid emails, duplicate placeholder emails

# Step 1 — turn "nan"/"" into real NaN
df["email"] = df["email"].replace({"nan": None, "": None})
# The column was object dtype, so NaN is stored as None after replace
# Normalise to actual NaN
df["email"] = df["email"].where(df["email"].notna())

# Step 2 — strip whitespace and lowercase
df["email"] = df["email"].str.strip().str.lower()

# Step 3 — validate format with a regex
EMAIL_REGEX = r"^[\w\.\+\-]+@[\w\-]+\.[a-z]{2,}$"

df["email_valid"] = df["email"].str.match(EMAIL_REGEX, na=False)

print("\n--- Email validation ---")
print(df[["email", "email_valid"]].head(15))
print(f"\nValid emails: {df['email_valid'].sum()}")
print(f"Invalid/missing: {(~df['email_valid']).sum()}")

# Flag placeholder emails as invalid too
placeholder_emails = {"email@example.com", "user@domain.com", "name@company.org"}
df["email_is_placeholder"] = df["email"].isin(placeholder_emails)
print(f"\nPlaceholder emails: {df['email_is_placeholder'].sum()}")


# ============================================================
# PART C: Cleaning Phone Numbers
# ============================================================

print("\n--- Raw phone values ---")
print(df["phone_number"].unique())
# Contains: "nan", "123-456-7890", "098-765-4321", "555-555-5555", " "

# Step 1 — strip and handle missing
df["phone"] = df["phone_number"].str.strip()
df["phone"] = df["phone"].replace({"nan": None, "": None})

# Step 2 — remove non-digit characters
df["phone_digits"] = df["phone"].str.replace(r"\D", "", regex=True)

# Step 3 — validate: a valid US number has 10 digits
df["phone_valid"] = df["phone_digits"].str.len() == 10

print("\n--- Phone cleaning ---")
print(df[["phone_number", "phone_digits", "phone_valid"]].head(10))
print(f"\nValid phones: {df['phone_valid'].sum()}")

# Step 4 — reformat to standard (123) 456-7890
def format_phone(digits):
    if pd.isna(digits) or len(str(digits)) != 10:
        return None
    return f"({digits[:3]}) {digits[3:6]}-{digits[6:]}"

df["phone_formatted"] = df["phone_digits"].apply(format_phone)
print(df[["phone_number", "phone_formatted"]].head(10))


# ============================================================
# PART D: Extracting Information from Strings with .str.extract()
# ============================================================

# Extract email domain
df["email_domain"] = df["email"].str.extract(r"@(.+)$")
print("\n--- Email domains ---")
print(df["email_domain"].value_counts())

# .str.extract() uses regex capture groups ()
# .str.extractall() extracts all matches (not just first)


# ============================================================
# PART E: str.contains() for Searching
# ============================================================

# Find all rows where position contains "Manager" or "Director"
leadership = df[df["position"].str.contains("Manager|Director", case=False, na=False)]
print(f"\nLeadership roles: {len(leadership)}")
print(leadership[["name", "position"]].drop_duplicates().sort_values("name"))


# ============================================================
# PART F: Putting it together — clean all string columns
# ============================================================

STR_COLS = ["name", "department", "position", "gender"]
for col in STR_COLS:
    df[col] = df[col].str.strip().str.title()

print("\n--- Cleaned sample ---")
print(df[STR_COLS].head(8))


# ============================================================
# EXERCISES
# ============================================================
# 1. The 'name' column has duplicates (same name, different rows).
#    After cleaning, list all unique names sorted alphabetically.
#
# 2. Using .str.contains(), count how many employees work in
#    a department that starts with the letter 'F' (Finance).
#
# 3. Create a column 'initials' = first letter of name + first letter
#    of department.  E.g. "Alice" in "HR" → "A-H".
#    Hint: use .str[0] to get the first character.
