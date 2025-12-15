import csv

with open ('data.csv', "r") as cf:
    reader = csv.reader(cf)
    for row in reader:
        print(row)
        
    print(reader)