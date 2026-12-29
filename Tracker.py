import json
import datetime
def load_expenses():
    try:
        with open("Expenses.json", "r") as f:
            return json.load(f)
    except FileNotFoundError:
        print("Starting with an empty expense list.")
        return []

def save_expenses(expenses_list):
    with open("Expenses.json", "w") as f:
        json.dump(expenses_list, f, indent=4)

def add_expense():
        
        # This is our dictionary where each input have its seperate place.
        expense = {}

        # This is the loop to ask as many input as user needed without any error.
        while True:

            # This try & except block is the main block for user input,
            try:
                amount = float(input("\nEnter amount of your Expence: "))
                category = input("What is the category of your Expence: ")
                description = input("Why this expense is commited: ")
                expense["amount"] = amount 
                expense["category"] = category
                expense["description"] = description
                expense["timestamp"] = datetime.datetime.now().strftime("%Y-%m-%d, %H:%M:%S")
                break

            except ValueError:
                print("Invalid Amount!")
        return expense
def total_expense(expenses_list):
    return sum(expense["amount"] for expense in expenses_list)

def average_expense(expenses_list):
    if not expenses_list:
        return 0
    return total_expense(expenses_list) / len(expenses_list)

def total_category_expense(expenses):

    # This is the dictionary representition of our categories.
    category_total = {}
    # This loop here, seperates all the categories and calculate their total seperately. So that you know in which your money goes.
    for expend in expenses:

        # This here seperates the categories of Category of expense and amount of expense.
        category = expend["category"]
        amount = expend["amount"]
        # This calculates the total expense for each category.
        if category in category_total:
            # print(f"{category} is in dictionary")
            category_total[category] += amount

        else:
            # print(f"{category} is not in dictionary")
            category_total[category] = amount

    return category_total

# This user-defined function calculates the total amount of expense according to the amount you have entered.
def total_expense(expenses):
    total = 0

    for expend in expenses:
        total += expend["amount"]

    return total


# This function displays the expenses for your convinience. In a proper manner, with every expense with its amount, category, and description.




#This function asks user whether he/she wants to edit an expense or not.

def edit_expense(expenses, edit_index, new_amount=None, new_category=None, new_description=None):
    if not 0 <= edit_index < len(expenses):
        return False
    if new_amount is not None:
        expenses[edit_index]["amount"] = new_amount
    if new_category is not None:
        expenses[edit_index]["category"] = new_category
    if new_description is not None:
        expenses[edit_index]["description"] = new_description
    expenses[edit_index]["updated_at"] = datetime.datetime.now().strftime("%Y-%m-%d, %H:%M:%S")
    save_expenses(expenses)
    return True



# This function asks user whether he/she wants to delete an expense or not.
def delete_expense(delete, expenses):
    if delete > len(expenses):
        print("Enter correct expense number.")
    else:
        expenses.pop(delete-1)
        print(f"Expense {delete} deleted Successfully!")                
        return True
            
        

# This function saves the expenses to a JSON file.
def save_expenses(expenses):
    with open("Expenses.json", "w") as f:
        json.dump(expenses, f, indent=4)
    print("Expenses saved to Expenses.json successfully!")
