#Name : NAVEEN KUMAR, ERP ID: RU-25-10872, UNIT 5, Q.No. 5.2

import pandas as pd
import matplotlib.pyplot as plt

# Create Student DataFrame
data = {
    "Name": ["Rahul", "Aman", "Naveen", "Priya", "Ravi",
             "Sneha", "Rohit", "Neha", "Amit", "Anjali",
             "Karan", "Pooja", "Vikas", "Riya", "Arjun",
             "Simran", "Mohit", "Kavya", "Sahil", "Divya"],

    "Python": [85, 70, 90, 45, 65, 80, 55, 95, 75, 88,
               60, 72, 40, 91, 78, 82, 67, 89, 50, 96],

    "Java": [80, 75, 92, 50, 68, 85, 60, 90, 78, 86,
             65, 70, 45, 94, 76, 88, 69, 84, 55, 98],

    "Math": [90, 65, 88, 40, 70, 82, 58, 96, 72, 85,
             62, 75, 48, 89, 80, 84, 66, 91, 52, 95],

    "English": [75, 80, 85, 55, 72, 78, 62, 92, 70, 90,
                68, 76, 50, 87, 82, 85, 71, 88, 60, 94],

    "Computer": [88, 72, 95, 48, 67, 86, 57, 98, 80, 89,
                 64, 74, 42, 93, 79, 90, 65, 87, 53, 97]
}

df = pd.DataFrame(data)

# Calculate subject averages
subjects = ["Python", "Java", "Math", "English", "Computer"]

print("Subject Averages:")
print(df[subjects].mean())

# Calculate total and percentage
df["Total"] = df[subjects].sum(axis=1)
df["Percentage"] = df["Total"] / 5

# Calculate Grades
def grade(p):
    if p >= 90:
        return "A"
    elif p >= 80:
        return "B"
    elif p >= 70:
        return "C"
    elif p >= 60:
        return "D"
    else:
        return "F"

df["Grade"] = df["Percentage"].apply(grade)

print("\nStudent Performance:")
print(df)

# Grade Distribution
grades = df["Grade"].value_counts().sort_index()

# 1. Bar Chart
averages = df[subjects].mean()

plt.figure(figsize=(9, 5))
bars = plt.bar(subjects, averages,
               color=["blue", "green", "orange", "red", "purple"],
               label="Average Marks")

plt.bar_label(bars, fmt="%.1f")
plt.title("Average Marks per Subject")
plt.xlabel("Subjects")
plt.ylabel("Average Marks")
plt.legend()
plt.grid(axis="y", alpha=0.3)
plt.savefig("bar_chart.png", dpi=300)
plt.show()

# 2. Pie Chart
plt.figure(figsize=(7, 6))

explode = [0.1 if x == grades.max() else 0
           for x in grades]

plt.pie(grades, labels=grades.index,
        autopct="%1.1f%%", explode=explode,
        startangle=90)

plt.title("Student Grade Distribution")
plt.legend(grades.index, title="Grades")
plt.savefig("pie_chart.png", dpi=300)
plt.show()

# 3. Histogram
plt.figure(figsize=(8, 5))

plt.hist(df["Percentage"], bins=6,
         color="skyblue", edgecolor="black",
         label="Student Percentages")

plt.title("Overall Percentage Distribution")
plt.xlabel("Percentage")
plt.ylabel("Number of Students")
plt.legend()
plt.grid(axis="y", alpha=0.3)
plt.savefig("histogram.png", dpi=300)
plt.show()

# Save Student Report
df.to_csv("student_report.csv", index=False)

print("\nAll Charts and Report Saved Successfully!")

