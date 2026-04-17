import pandas as pd
import matplotlib.pyplot as plt

# Step 1: Create employee data
data = {
    "EmployeeID": [1, 2, 3, 4, 5],
    "Name": ["Alice", "Bob", "Charlie", "David", "Eva"],
    "Age": [25, 30, 35, 28, 32],
    "Salary": [40000, 50000, 60000, 45000, 52000],
    "Department": ["HR", "IT", "Finance", "IT", "HR"]
}

df = pd.DataFrame(data)

# Step 2: Save to CSV
df.to_csv("employees.csv", index=False)
print("CSV file created!")

# Step 3: Read CSV file
df = pd.read_csv("employees.csv")

# Step 4: Fetch single feature (column)
print("\nSalaries:")
print(df["Salary"])

# Step 5: Fetch multiple features
print("\nName and Salary:")
print(df[["Name", "Salary"]])

print("\nName and Age: ")
print(df[["Name", "Age"]])

print("\nName ,Age and Salary:")
print(df[["Name","Age","Salary"]])

# Step 6: Visualization

# Bar chart: Name vs Salary
plt.figure()
plt.bar(df["Name"], df["Salary"], color='skyblue')
plt.title("Employee Salary")
plt.xlabel("Name")
plt.ylabel("Salary")
plt.show()

# Scatter plot: Age vs Salary
plt.figure()
plt.scatter(df["Age"], df["Salary"], color='red')
plt.title("Age vs Salary")
plt.xlabel("Age")
plt.ylabel("Salary")
plt.show()