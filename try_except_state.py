import csv
data = [
  ['Item', 'Quantity'],
  ['Blender', 2],
  ['Posters', 30],
  ['Shoes', 2]
]
try:
    with open('packing_list.csv','r') as csv_file:
    
         csv_reader=csv.reader(csv_file)
         for row in csv_reader:
            list_items=row
            print(list_items)

except FileNotFoundError:
        print('Packing list file not found. Creating a new one.')
        with open('packing_list.csv', 'w', newline='') as file:
            csv_writer = csv.writer(file)
            csv_writer.writerows(data)
    
       

