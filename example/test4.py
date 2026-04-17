import csv
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet

employees = []

# Take input for ONE employee
print("Enter Employee Details")
name = input("Enter Name: ")
salary = float(input("Enter Salary: "))

# Default values
age = 25
dept = "IT"

emp = {
    "ID": 1,
    "Name": name,
    "Age": age,
    "Department": dept,
    "Salary": salary
}

# IMPORTANT: add to list
employees.append(emp)

# Save to CSV
with open("employees.csv", "w", newline="") as file:
    writer = csv.DictWriter(file, fieldnames=employees[0].keys())
    writer.writeheader()
    writer.writerows(employees)

print("\nCSV file created successfully!")

# Generate PDF
doc = SimpleDocTemplate("salary_slips.pdf")
styles = getSampleStyleSheet()
content = []

for emp in employees:
    text = f"""
    Employee ID: {emp['ID']}<br/>
    Name: {emp['Name']}<br/>
    Age: {emp['Age']}<br/>
    Department: {emp['Department']}<br/>
    Salary: {emp['Salary']}<br/>
    ------------------------------<br/>
    """
    content.append(Paragraph(text, styles["Normal"]))
    content.append(Spacer(1, 12))

doc.build(content)

print("PDF Salary slip generated!")

# Search employee
search_name = input("\nEnter employee name to search: ")

for emp in employees:
    if emp["Name"].lower() == search_name.lower():
        print("\nEmployee Details:")
        for key, value in emp.items():
            print(f"{key}: {value}")
        break
else:
    print("Employee not found!")