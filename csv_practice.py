# Reflection
# 1. I think doing the same task is easier in Python than Excel because in Python, you can automate tasks instead of manually repeating the same steps. But, I think that excel is easier to edit and graph data.
# 2. A business process that can benefit from an append-mode log file would be keeping track of daily sales. They could add new records without deleting older records. 


import csv

# Exercise 2
with open("data/sales.csv", "r") as file:
    reader = csv.reader(file)

    for row in reader:
        print(row)

# Exercise 3
with open ("data/sales.csv", "r") as file:
    reader = csv.reader(file)
    header = next(reader)
    print("Header:", header)
    for row in reader:
        print(row)

# Exercise 4
total_revenue = 0
with open("data/sales.csv", "r") as file:
    reader = csv.reader(file)
    next(reader)
    for row in reader:
        product = row[0]
        price = float(row[1])
        quantity = int(row[2])
        total = price * quantity
        total_revenue += total
        print(f"{product}: {quantity} units x ${price:.2f} = ${total:.2f}")
print(f"Total revenue: ${total_revenue:.2f}")

# Exercise 5
rows_written = 0
original_rows = 0
with open("data/sales.csv", "r") as file:
    reader = csv.reader(file)
    next(reader)
    with open("data/cleaned.csv", "w", newline="") as output:
        writer = csv.writer(output)
        writer.writerow(["Product", "Price", "Qty", "Total"])
        for row in reader:
            original_rows += 1
            product = row[0]
            price = float(row[1])
            quantity = int(row[2])
            total = price * quantity
            if total > 100:
                writer.writerow([product, price, quantity, f"{total:.2f}"])
                rows_written += 1
print(f"Rows written: {rows_written} out of {original_rows}")

# Exercise 6
dict_total = 0
with open("data/sales.csv", "r") as file:
    reader = csv.DictReader(file)
    for row in reader:
        product = row["product"]
        price = float(row["price"])
        quantity = int(row["quantity"])
        total = price * quantity
        dict_total += total
        print(f"{product}: {quantity} units x ${price:.2f} = ${total:.2f}")
print(f"Total revenue: ${dict_total:.2f}")
print(f"Totals match: {dict_total == total_revenue}")
#I'd prefer using csv.reader when working with column numbers
#I'd prefer using DictReader when working with column names

# Exercise 7
sales_summary = {}
with open("data/sales.csv", "r") as file:
    reader = csv.DictReader(file)
    for row in reader:
        product = row["product"]
        price = float(row["price"])
        quantity = int(row["quantity"])
        total = price * quantity
        if product in sales_summary:
            sales_summary[product] += total
        else:
            sales_summary[product] = total
for product in sorted(sales_summary):
    print(f"{product}: ${sales_summary[product]:.2f}")

# Exercise 8
from datetime import datetime
with open("data/run_log.txt", "a") as file:
    timestamp = datetime.now()
    file.write(f"{timestamp} - Total revenue: ${total_revenue:.2f}\n")
