
import csv

with open("students.csv", "r") as file:
    reader = csv.DictReader(file)

    with open("passed.csv", "w", newline="") as newfile:
        writer = csv.writer(newfile)

        writer.writerow(["name", "marks"])

        for row in reader:
            if int(row["marks"]) >= 40:
                writer.writerow([row["name"], row["marks"]])

print("Passed students saved successfully!")
