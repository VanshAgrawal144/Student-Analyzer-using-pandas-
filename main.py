import pandas as pd

# Reading CSV file
df = pd.read_csv("students.csv")

print("\n========== STUDENT RECORDS ==========")
print(df)

# Basic information
print("\nTotal Students:", df.shape[0])

print("\n========== SUBJECT AVERAGES ==========")

print("Maths Average:", df['Maths'].mean())
print("Physics Average:", df['Physics'].mean())
print("Chemistry Average:", df['Chemistry'].mean())

# Calculate total marks
df['Total'] = df['Maths'] + df['Physics'] + df['Chemistry']

# Calculate percentage
df['Percentage'] = (df['Total'] / 300) * 100

# Assign grades
df['Result'] = df['Percentage'].apply(
    lambda x: 'Pass' if x >= 33 else 'Fail'
)

print("\n========== PERFORMANCE REPORT ==========")
print(df[['Name', 'Total', 'Percentage', 'Result']])

# Highest scorer
highest = df.loc[df['Total'].idxmax()]

print("\n========== TOPPER ==========")
print(highest)

# Lowest scorer
lowest = df.loc[df['Total'].idxmin()]

print("\n========== LOWEST SCORER ==========")
print(lowest)

# Top 3 students
top_students = df.sort_values(
    by='Percentage',
    ascending=False
).head(3)

print("\n========== TOP 3 STUDENTS ==========")
print(top_students[['Name', 'Percentage']])

# Passed students
passed = df[df['Result'] == 'Pass']

print("\n========== PASSED STUDENTS ==========")
print(passed[['Name', 'Percentage']])

# Failed students
failed = df[df['Result'] == 'Fail']

print("\n========== FAILED STUDENTS ==========")
print(failed[['Name', 'Percentage']])

# Overall class performance
print("\n========== CLASS SUMMARY ==========")

print("Class Average:", df['Percentage'].mean())
print("Students Passed:", len(passed))
print("Students Failed:", len(failed))

# Save updated report
df.to_csv("student_report.csv", index=False)

print("\nReport saved successfully!")
