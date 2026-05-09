# Functionsss
# Dashboard
def gotoDashboard():
    print("-------------------------------------------")
    print("Welcome to Dashboard")
    print("-------------------------------------------")
    for i,j in dashboard.items():
        print(f" {i}. {j}",end="\n")
    while True:
        option = int(input("Enter an option: "))
        match option:
            case 1: addExpenses() 
            case 2: viewExpenses()
            case 3: calculateTotal()
            case 4: deleteExpenses()
            case 5: 
                print("Exiting Dashboard.......")
                return
            case _:
                print("Invalid option")


# Adding expenses 
def addExpenses():
    print("-------------------------------------------")
    print("Add your expenses here!")
    print("-------------------------------------------")
    while True:
        addExpCategory = input("Enter Expense category (q to quit from Add Expenses): ")
        if addExpCategory.lower() == "q":
            break
        else: 
            expAmount = float(input("Enter amount of your expense: "))
            expense = {
                "category" : addExpCategory,
                "amount" : expAmount
            }
        expenses.append(expense)
        print("------------------------------------------------------------")
        print(f"Expense : {addExpCategory} and Amount : {expAmount} added")
        print("------------------------------------------------------------")

        
# View Expenses
def viewExpenses():
    print("-------------------------------------------")
    print("Expenses you stored earlier")
    print("-------------------------------------------")
    if not expenses:
        print("No expenses are added!")
        return
    for i in expenses:
       print(f"{i["category"]} - {i["amount"]}")
    option = input("Enter q to exit from View Expenses: ")
    if option.lower() == "q":
        return 

    
    
# calculateTotal Expenses
def calculateTotal():
    print("-------------------------------------------")
    print("Calculating Your Total Expenses")
    print("-------------------------------------------")
    if not expenses:
        print("You have no expenses stored!")
    total = 0
    for expense in expenses:
        total += expense["amount"]
    print(f"The total Expenses are :{total}")
    option = input("Enter q to exit from calculation of Expenses: ")
    if option.lower() == "q":
        return 


def deleteExpenses():
    print("********************************************")
    print("Think Before you delete Total expenses!!!!!")
    print("********************************************")
    option = input("Delete all your expenses(y/n)?? ")
    if option.lower() == "y":
        expenses.clear()
        print("-------------------------------------------")
        print("All your expenses are deleted permanently")
        print("-------------------------------------------")
        return


# Help
def help():
    print("-------------------------------------------")
    print("Help Section")
    print("-------------------------------------------")
    print("1. Use Dashboard to manage expenses.")
    print("2. Add expenses using category and amount.")
    print("3. View all stored expenses.")
    print("4. Calculate total spending.")
    print("7. Delete your expenses")
    print("6. Enter q wherever needed to exit.")
    print("7. Choose valid menu options only.")

# About
def about():
    print("-------------------------------------------")
    print("About Expense Tracker!")
    print("-------------------------------------------")
    print("This is a simple core Python Application used to store and manage daily expenses")
    print("Features are \n 1. Add Expenses \n 2. View Expenses \n 3. Calculate Total Exepenses \n 4. Delete Expenses")
    print("This is built using Python Fundamentals like : loops, functions, dictionaries, lists")


# # History
# def showHistory():
#     print("This is History page")


# UI
print("        Track your daily Expenses!         ")
print("-----------------------------------------------------------------------------------")

# menu
print("Main Menu\n 1. Dashboard\n 2. About\n 3. Help\n 4. Exit")
print("------------------------------------------------------------------------------------")
menu = {1: "Dashboard" , 2: "About" , 3: "Help", 4: "Exit"}

# Dashboard
dashboard = {1: "Add Expenses", 2: "View Expenses", 3: "Caluclate Total Expenses", 4: "Delete Expenses", 5: "Exit"}
expenses = []


# Always true
while True:
    menuOp = int(input("Enter an option to naviagte : "))
    if menuOp in menu:
        print("-----------------------------------------------------------------------------------")
        print(f"You selected : {menu.get(menuOp)}")
        print("-----------------------------------------------------------------------------------")
        match menuOp:
            case 1: gotoDashboard()
            # case 2: showHistory()
            case 2: about()
            case 3: help()
            case 4: 
                print("Exiting from Main Menu......")
                break
            case _: print("Invalid option")
    else:
        print("Oops! Try again")
        

    
