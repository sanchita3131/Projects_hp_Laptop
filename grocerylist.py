print("Welcome to your Grocery List!")
grocery_list=["Veggies"]
while True:
  try:
   choice=int(input("Enter a choice:\n1.Add items\n2.Remove items\n3.View my list\n"))
   if choice==1:
    item_add=input("Add item to list:\n")
    grocery_list.append(item_add)
   elif choice==2:
    num=input("Enter item name to delete:\n")
    if num in grocery_list:
         grocery_list.remove(num)
    else:
         print("Item not in found in the list.")
   elif choice==3:
    print(grocery_list)
   else :
    print('WRONG OPTION')
  except ValueError:
     print("Select an option from(1-4)")    



     