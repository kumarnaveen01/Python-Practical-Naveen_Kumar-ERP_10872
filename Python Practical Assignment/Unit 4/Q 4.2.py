#Name : NAVEEN KUMAR, ERP ID: RU-25-10872, UNIT 4, Q.No. 4.2

import csv
import json
import xml.etree.ElementTree as ET

# Create CSV file
records = [
    ["ID", "Name", "Branch", "Score", "Status"],
    [1, "Rahul", "CSE", 85, "Pass"],
    [2, "Aman", "IT", 65, "Pass"],
    [3, "Naveen", "CSE", 90, "Pass"],
    [4, "Priya", "ECE", 45, "Fail"],
    [5, "Ravi", "IT", 75, "Pass"],
    [6, "Sneha", "ECE", 80, "Pass"],
    [7, "Rohit", "CSE", 55, "Fail"],
    [8, "Neha", "IT", 95, "Pass"],
    [9, "Amit", "ECE", 70, "Pass"],
    [10, "Anjali", "CSE", 88, "Pass"]
]

with open("students.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerows(records)

# Read CSV file
with open("students.csv", "r") as f:
    reader = csv.DictReader(f)
    data = list(reader)

# Calculate statistics
scores = [int(row["Score"]) for row in data]

print("Total Records:", len(data))
print("Mean:", sum(scores) / len(scores))
print("Minimum:", min(scores))
print("Maximum:", max(scores))

# Group statistics
groups = {}

for row in data:
    branch = row["Branch"]
    score = int(row["Score"])

    if branch not in groups:
        groups[branch] = []

    groups[branch].append(score)

print("\nBranch Statistics:")
for branch, marks in groups.items():
    print(branch, "Count:", len(marks),
          "Mean:", sum(marks)/len(marks),
          "Min:", min(marks),
          "Max:", max(marks))

# Filter records with score >= 60
cleaned = []

for row in data:
    if int(row["Score"]) >= 60:
        cleaned.append(row)

# Export JSON file
with open("students.json", "w") as f:
    json.dump(cleaned, f, indent=4)

# Export XML file
root = ET.Element("Students")

for row in cleaned:
    student = ET.SubElement(root, "Student")

    for key, value in row.items():
        ET.SubElement(student, key).text = value

tree = ET.ElementTree(root)
ET.indent(tree, space="    ")
tree.write("students.xml", encoding="utf-8", xml_declaration=True)

# Export HTML report
html = """
<html>
<head>
<title>Student Report</title>
<style>
body { font-family: Arial; background: #f2f2f2; }
table { border-collapse: collapse; width: 80%; margin: 20px auto; }
th { background: navy; color: white; }
td, th { border: 1px solid gray; padding: 10px; text-align: center; }
h2 { text-align: center; }
</style>
</head>
<body>
<h2>Student Report</h2>
<table>
<tr><th>ID</th><th>Name</th><th>Branch</th>
<th>Score</th><th>Status</th></tr>
"""

for row in cleaned:
    html += "<tr>"
    for value in row.values():
        html += "<td>" + str(value) + "</td>"
    html += "</tr>"

html += "</table></body></html>"

with open("students.html", "w") as f:
    f.write(html)

print("\nFiltered Records:", len(cleaned))
print("JSON, XML and HTML files created successfully!")
