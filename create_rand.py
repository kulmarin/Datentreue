import csv
import random

# Name of the output CSV file
filename = "products"

# Define column names
fields = ["product_ID", "price", "amount"]

# Generate 5 rows of random data
rows = []
maxN=5
for i in range(maxN):
    product_id = i + 1                      # product_ID = 1,2,3,4,5
    price = random.randint(1, 100)          # random 1–100
    amount = random.randint(1, 100)         # random 1–100
    rows.append([product_id, price, amount])

# Write the CSV file
filename = filename+str(maxN)+".csv"
with open(filename, "w", newline="") as csvfile:
    writer = csv.writer(csvfile)
    writer.writerow(fields)
    writer.writerows(rows)

print("CSV file created:", filename)
