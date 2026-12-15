import csv

with open('output.csv', 'w', encoding='utf-8', newline='') as file:
    writer = csv.writer(file)
    writer.writerow(['name', 'marks'])
    writer.writerows([['Ravi', 80], ['Neha', 90]])