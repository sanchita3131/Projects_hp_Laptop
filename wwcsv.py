import csv
max_sales = 0
bestseller = None

with open('Bestseller - Sheet1.csv', 'r', encoding='utf8') as csv_file:
    csv_reader = csv.reader(csv_file)
    next(csv_reader)  
    for row in csv_reader:
        current_sales = float(row[4])  
        if current_sales > max_sales:
            max_sales = current_sales
            bestseller = row

print("Book with the highest sales is:", bestseller[0])













 