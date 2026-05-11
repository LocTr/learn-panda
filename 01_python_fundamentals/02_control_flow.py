# ============================================================
# Tutorial 2: Control Flow — if / for / while
# ============================================================

# ----- 1. if / elif / else -----

salary = 72000
performance = "A"

if salary >= 100_000:
    tier = "Senior"
elif salary >= 60_000:
    tier = "Mid"
else:
    tier = "Junior"

print(f"Salary tier: {tier}")   # Mid

# Combining conditions with  and / or / not
is_eligible_for_raise = (performance == "A" or performance == "B") and salary < 80_000
print(f"Eligible for raise: {is_eligible_for_raise}")  # True

# Ternary (one-line if/else)
label = "High earner" if salary >= 70_000 else "Average earner"
print(label)

# Comparison operators:  ==  !=  >  <  >=  <=
# Logical  operators:    and   or   not
# Identity operators:    is    is not   (compare object identity, use for None)
bonus = None
if bonus is None:
    print("No bonus assigned yet.")


# ----- 2. for loops -----

departments = ["HR", "Finance", "IT", "Sales", "Marketing"]

# Basic iteration
for dept in departments:
    print(dept)

# range(start, stop, step)  — stop is exclusive
for i in range(5):
    print(i, end=" ")   # 0 1 2 3 4
print()

for i in range(1, 10, 2):
    print(i, end=" ")   # 1 3 5 7 9
print()

# enumerate — get index and value together
for idx, dept in enumerate(departments, start=1):
    print(f"{idx}. {dept}")

# Loop over a dictionary
employee = {"name": "Alice", "age": 30, "dept": "HR"}
for key, value in employee.items():
    print(f"  {key}: {value}")

# List comprehension — concise way to build a list
salaries = [45000, 72000, 55000, 90000, 61000]
high_salaries = [s for s in salaries if s >= 60_000]
print(high_salaries)   # [72000, 90000, 61000]

# Comprehension with transformation
formatted = [f"${s:,}" for s in salaries]
print(formatted)  # ['$45,000', '$72,000', ...]


# ----- 3. while loops -----

count = 0
total = 0
while count < len(salaries):
    total += salaries[count]
    count += 1

average = total / len(salaries)
print(f"Average salary: ${average:,.0f}")

# break — exit the loop early
for dept in departments:
    if dept == "IT":
        print(f"Found IT department!")
        break   # stop looking
else:
    # The else block runs only if the loop finished WITHOUT break
    print("IT department not found.")

# continue — skip the current iteration
for s in salaries:
    if s < 60_000:
        continue    # skip low salaries
    print(f"  Qualifying salary: ${s:,}")


# ----- 4. Nested loops -----

positions = ["Manager", "Analyst"]
for dept in ["HR", "Finance"]:
    for pos in positions:
        print(f"  {dept} - {pos}")


# ----- 5. Useful built-ins for loops -----

scores = [88, 95, 72, 60, 91]

print(f"min:  {min(scores)}")     # 60
print(f"max:  {max(scores)}")     # 95
print(f"sum:  {sum(scores)}")     # 406
print(f"len:  {len(scores)}")     # 5
print(f"avg:  {sum(scores)/len(scores):.1f}")  # 81.2

print(f"sorted asc:  {sorted(scores)}")               # [60, 72, 88, 91, 95]
print(f"sorted desc: {sorted(scores, reverse=True)}")  # [95, 91, 88, 72, 60]

# any() and all()
print(any(s >= 90 for s in scores))   # True  — at least one >= 90
print(all(s >= 60 for s in scores))   # True  — every score >= 60


# ============================================================
# EXERCISES
# ============================================================
# 1. Given this list of performance scores:
#    scores = ["A", "C", "B", "F", "A", "D"]
#    Print "Pass" for A/B/C and "Fail" for D/F.
#
# 2. Use a list comprehension to extract only employees with
#    salary > 60000 from:
#    salaries = [45000, 72000, 55000, 90000, 61000]
#
# 3. Write a while loop that doubles a starting value (1)
#    until it exceeds 1000, printing each doubled value.
