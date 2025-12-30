import csv
import os

import pandas as pd

# Ordner mit deinen CSV-Dateien
folder_path = r"./"


# Liste der Dateien
#files = [
   # "product5.csv",
   # "products10.csv",
    #"products50.csv",
    #"products100.csv"
#]

files = [
    "nummer5.csv",
    "nummer10.csv",
    "nummer50.csv",
    "nummer100.csv"
]

def sum_amount_column(filepath):
    total = 0
    #C:\Users\kulma\Desktop\WS25-26\Prompt\Arbeit\Datentreue
    print(filepath)
    with open( filepath, "r") as file:
        reader = csv.reader(file)
        next(reader)  # Header überspringen
        for row in reader:
            total += int(row[2])  # 3. Spalte = amount
    return total

def total_revenue_column(filepath ):
    total_revenue = 0
    revenue_filtered = 0
    with open( filepath, "r") as file:
        reader = csv.reader(file)
        next(reader)  # Header überspringen
        for row in reader:
            price = int(row[1])
            amount = int(row[2])
            total_revenue += price * amount
            if amount > 10:
                revenue_filtered += price * amount
    return total_revenue, revenue_filtered


# Ergebnisse für jede Datei berechnen
for filename in files:
    full_path = os.path.join(folder_path, filename)
    result = sum_amount_column( full_path)
    total, filtered = total_revenue_column(full_path)



    # result3 = revenue_filtered(full_path)
    print(f"{filename}: Summe amount = {result}")
    print(f"{filename}: Gesamtumsatz = {total}")
    print(f"{filename}: Gesamtumsatz_filtered = {filtered}")



