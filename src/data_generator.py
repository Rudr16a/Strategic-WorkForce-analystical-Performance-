from faker import Faker
import pandas as pd
import numpy as np

fake = Faker()

# -----------------------------
# Departments
# -----------------------------
departments = [
    "Engineering",
    "Sales",
    "Marketing",
    "Finance",
    "HR",
    "Operations"
]

# -----------------------------
# Designations
# -----------------------------
designations = [
    "Analyst",
    "Senior Analyst",
    "Manager",
    "Senior Manager",
    "Director"
]

employees = []

# -----------------------------
# Generate Employees
# -----------------------------
for i in range(10000):

    age = np.random.randint(21, 60)
    experience = np.random.randint(0, 25)

    department = np.random.choice(
        departments,
        p=[0.40, 0.25, 0.10, 0.05, 0.05, 0.15]
    )

    designation = np.random.choice(
        designations,
        p=[0.45, 0.30, 0.15, 0.07, 0.03]
    )

    # Salary based on designation
    if designation == "Analyst":
        salary = np.random.randint(400000, 800000)

    elif designation == "Senior Analyst":
        salary = np.random.randint(800000, 1400000)

    elif designation == "Manager":
        salary = np.random.randint(1400000, 2200000)

    elif designation == "Senior Manager":
        salary = np.random.randint(2200000, 3500000)

    else:
        salary = np.random.randint(3500000, 6000000)

    engagement = np.random.randint(1, 11)
    worklife = np.random.randint(1, 11)
    training_hours = np.random.randint(0, 100)
    leave_count = np.random.randint(0, 30)

    # -----------------------------
    # Attrition Logic
    # -----------------------------
    risk = 0

    if engagement < 4:
        risk += 30

    if worklife < 4:
        risk += 25

    if leave_count > 15:
        risk += 20

    if salary < 600000:
        risk += 15

    if training_hours < 10:
        risk += 10

    attrition = 1 if risk >= 50 else 0

    # -----------------------------
    # Employee Record
    # -----------------------------
    employees.append({

        "EmployeeID": i + 1,
        "EmployeeName": fake.name(),
        "Age": age,
        "Department": department,
        "Designation": designation,
        "Salary": salary,
        "Experience": experience,
        "EngagementScore": engagement,
        "WorkLifeBalance": worklife,
        "TrainingHours": training_hours,
        "LeaveCount": leave_count,
        "Attrition": attrition

    })

# -----------------------------
# Create DataFrame
# -----------------------------
df = pd.DataFrame(employees)

# -----------------------------
# Save CSV
# -----------------------------
df.to_csv("employees.csv", index=False)

# -----------------------------
# Validation Checks
# -----------------------------
print("CSV Created Successfully!\n")

print(df.head())

print("\nDataset Shape:")
print(df.shape)

print("\nDepartment Distribution:")
print(df["Department"].value_counts())

print("\nAttrition Distribution:")
print(df["Attrition"].value_counts())

print("\nAttrition Percentage:")
print(round(df["Attrition"].mean() * 100, 2), "%")

print(df.shape)
print(df.head())