import csv
import json

summary = {}

with open("employees01.csv", "r") as file:
    reader = csv.DictReader(file)

    for row in reader:
        dept = row["department"]
        salary = int(row["salary"])

        if dept not in summary:
            summary[dept] = {
                "count": 0,
                "total_salary": 0
            }

        summary[dept]["count"] += 1
        summary[dept]["total_salary"] += salary

with open("summary.json", "w") as file:
    json.dump(summary, file, indent=4)