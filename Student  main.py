import csv

students = [
    ["Name", "Maths", "Science", "English"],
    ["Arun", 85, 90, 78],
    ["Bala", 45, 55, 60],
    ["Kumar", 30, 25, 40],
    ["Ravi", 95, 88, 92],
    ["Priya", 75, 80, 85]
]

with open("students.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerows(students)

results = []

with open("students.csv", "r") as file:
    reader = csv.DictReader(file)

    for row in reader:
        marks = [
            int(row["Maths"]),
            int(row["Science"]),
            int(row["English"])
        ]

        total = sum(marks)
        average = total / 3
        status = "Pass" if min(marks) >= 35 else "Fail"

        results.append({
            "Name": row["Name"],
            "Total": total,
            "Average": round(average, 2),
            "Status": status
        })

topper = max(results, key=lambda x: x["Total"])

with open("report.txt", "w") as file:
    file.write("STUDENT MARKS REPORT\n")

    for student in results:
        file.write(str(student) + "\n")

    file.write("\nHighest Scorer: " + topper["Name"])

print("Report generated successfully!")
print("Highest Scorer:", topper["Name"])
