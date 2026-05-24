''''Create a program to log daily expenses and categorize them. Perform following operations:
● Add, view, and delete expenses
● Calculate total monthly expenses'''

from datetime import datetime
def main():
    while True:
        option=int(input(
            "Enter your choice:\n"
            "1.Add expenses\n"
            "2.View expenses\n"
            "3.Delete Expenses\n"
            "4.Display total monthly expenses\n"
            "5.Exit\n"))
        if option==1:
            add_expenses()
        elif option==2:
            view_expenses()
        elif option==3:
            delete_expenses()
        elif option==4:
            display()
        elif option==5:
            exit()
        else:
            print("Option does not exist.")
expenses=[]

def add_expenses():
    date_input=input("Add your date(YYYY/MM/DD).Leave empty for default date:\n")
    try:
        if date_input:
            log_date=datetime.strptime(date_input,"%Y/%m/%d").date()
        else:
            log_date=datetime.now().date() 
    except:
        print('Please enter date with a slash(/)')

    category=input("Add category:")
    amount=int(input("Enter amount spent:\n"))

    expenses.append({"Category": category, "Amount": amount,"Date":log_date})

def view_expenses():
    print(expenses)
    
def delete_expenses():
    delete_category=input("Enter a category to delete it:")
    if delete_category in expenses:
        expenses[delete_category].pop()
    else:
        print("ERRORRRRRRRRRRRRRRRRRRRRRRRRRR")

def display():
    year=int(input("Enter year to check total yearly expenses:"))
    month=int(input("Enter  month to check total monthly expenses:"))
    #print(year)
    #print(month)
    total = 0
    try:
        for expense in expenses:
            #print(expense)
            expense_year = expense["Date"].year
            #print(expense_year)
            expense_month = expense["Date"].month
            #print(expense_month)
            if expense_year == year and expense_month== month:
                total = total + expense["Amount"]
        print(f"Total expenses for {month}/{year}: {total}")
    except:
        print("No expenses for the entered year and month")

def exit():
    print("---------------THE END-------------------")

main()