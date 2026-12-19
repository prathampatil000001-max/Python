import json
import csv

with open("data.json", "r", encoding="utf-8") as file:
    data = json.load(file)

    headers = []
    remaining_rows = []

    for i in data[0].keys():
        headers.append(i)

    for j in data:
        val = []

        for k in j.values():
            val.append(k)

        remaining_rows.append(val)

with open("output.csv", "w", encoding="utf-8", newline="") as csvfile:
    write = csv.writer(csvfile)

    write.writerow(headers)
    write.writerows(remaining_rows)