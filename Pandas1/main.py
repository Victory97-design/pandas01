import pandas as pd
from tabulate import tabulate
    
record = {
    "Name":[],
    "Roll":[],
    "Age":[],
    "Science":[],
    "Mathematics":[],
    "English":[],
    "Computer":[]
}

subjects = ["Science","Mathematics","English","Computer"]

full_marks = len(subjects) * 100

for i in range(10):
    n = input("Enter Name: ")
    r = int(input("Enter Roll No: "))
    a = int(input("Enter Age: "))
    s = int(input("Enter Science: "))
    if s>100 or s<0:
        s = int(input("Enter Science (0-100): "))
    m = int(input("Enter Mathematics: "))
    if m>100 or m<0:
        m = int(input("Enter Mathematics (0-100): "))
    e = int(input("Enter English: "))
    if e>100 or e<0:
        e = int(input("Enter English (0-100): "))
    c = int(input("Enter Computer: "))
    if c>100 or c<0:
        c = int(input("Enter Computer (0-100): "))

    record["Name"].append(n)
    record["Roll"].append(r)
    record["Age"].append(a)
    record["Science"].append(s)
    record["Mathematics"].append(m)
    record["English"].append(e)
    record["Computer"].append(c)


# Display the complete DataFrame.
df = pd.DataFrame(record)
print(df)

# Set Name as the index.
df = df.set_index("Name")

# Display the records of students whose Science marks are above 80.
com_science = df[df["Science"]>80]
print(com_science)
print()

# Display the names and total marks of students who scored above 250 overall.
df["Total"]=df[subjects].sum(axis=1)
print(df)
print()

# Calculate each student's total and average marks and add them as new columns.
df["Average"]= df["Total"] / len(subjects)
print(df)
print()

# Add a Result column: Average ≥ 40: Pass, Average below 40: Fail
df["Percentage"] = (df["Total"] / full_marks) * 100
status = []
for x in df["Percentage"]:
    if x>=40:
        status.append("Pass")
    else:
        status.append("Fail")
df["Status"] = status
print(df)
print()

# Find the student with the highest total marks.
total_comp = df[df["Total"]==df["Total"].max()]
print(total_comp)
print()

# Sort all students according to their total marks in descending order.
df = df.sort_values("Total",ascending=False)
print(df)
print()

# Display the top three students.
print(df.head(3))
print()

# Save the final DataFrame into student_result.csv.
df.to_csv("student_result.csv")
print("Saved")
print()

# Read the CSV file again.
df = pd.read_csv("student_result.csv")
print("Read")
print()
df = df.set_index("Name")

# Increase the Computer marks of one student by 5.
std = "Shyam"
if std in df.index:
    df.loc[std,"Computer"]+=5

# Update the CSV file with the modified DataFrame.
df.to_csv("student_record.csv")
print("Updated")
print(tabulate(df, headers="keys", tablefmt="simple_grid"))









