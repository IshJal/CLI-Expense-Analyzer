import csv
import random
import os
from pyfiglet import Figlet
from tabulate import tabulate
from datetime import datetime

# -----------------------------DISPLAY TITLE ----------------------------------


def display_title():
    my_fonts = ["digital", "cybermedium", "doom", "drpepper", "ogre"]
    figlet = Figlet()
    chosen_font = random.choice(my_fonts)
    figlet.setFont(font=chosen_font)
    print(figlet.renderText("Expense Analyzer"))

# ----------------------------SETTING UP CSV FILE------------------------------


def setup_file():
    while True:
        file_name = input("Enter expense file Name: ").strip()
        if not file_name.endswith(".csv"):
            print("Error: Please enter a CSV file")
            continue
        elif os.path.exists(file_name):
            print("Using existing file")
            return file_name
        else:
            try:
                with open(file_name, "w", newline="") as file:
                    writer = csv.writer(file)
                    writer.writerow(["date", "category", "amount", "description"])
                print(f"New file named {file_name} created")
                return file_name
            except OSError:
                print("Error: Unable to create file. Please try again")

# -----------------------------DISPLAY THE MENU-----------------------------------


def menu():
    menu = [
        ["1", "Add a new expense"],
        ["2", "View total expenses"],
        ["3", "View expenses by category"],
        ["4", "View highest expense"],
        ["5", "View monthly summary"],
        ["6", "Exit"],
    ]
    print(tabulate(menu, headers=["Number", "Operation"], tablefmt="grid"))


# ------------------------USER SELECTION FROM THE MENU----------------------------
def get_menu_choice():
    while True:
        choice = input("Select the required operation number: ").strip()

        if not choice.isdigit():
            print("Invalid input. Please enter a number")
            continue

        choice = int(choice)
        if choice < 1 or choice > 6:
            print("Selected operation is not in the menu. Please try again!")
            continue
        else:
            return choice

# -------------------------ADD EXPENSE (to csv file)------------------------------


def add_new_expense(file_name):
    print("Adding a new expense. Please follow the instructions....")
    while True:
        date = input("Enter a Date: ").strip()
        try:
            datetime.strptime(date, "%Y-%m-%d")
            break
        except ValueError:
            print("Invalid date format. Please make sure the date is of YYYY-MM-DD format")

    category = input("Enter a Category: ").strip()

    while True:
        amount = input("Enter a Amount: ").strip()
        try:
            amount = float(amount)
            if amount < 0:
                print("Amount cannot be negative.")
                continue
            break
        except ValueError:
            print("Invalid amount.Please enter a number")

    description = input("Enter a Description: ").strip()

    try:
        with open(file_name, "a", newline="") as file:
            writer = csv.writer(file)
            writer.writerow([date, category, amount, description])
        print("Expense added sucessfully!\n")
        input("Press Enter to return to the main menu....")
    except OSError:
        print("Error: Unable to write to this file")

# --------------------CALCULATE TOTAL EXPENSES (from the csv file)-------------------


def total_expense(file_name):
    total = 0.0
    rows_found = False
    try:
        with open(file_name, "r", newline="") as file:
            reader = csv.DictReader(file)
            for row in reader:
                rows_found = True
                try:
                    total += float(row["amount"])
                except ValueError:
                    continue
        if not rows_found:
            return 0.0
        else:
            return total
    except FileNotFoundError:
        return None

# ---------------------------PRINT TOTAL EXPENSES-----------------------------------


def print_total_expense(file_name):
    total = total_expense(file_name)

    if total is None:
        print("File not Found. Cannot calculate total expenses.\n")
    elif total == 0.0:
        print("No expenses recorded yet.\n")
    else:
        print(f"Total expenses: ${total:.2f}.\n")
    input("Press Enter to return to the main menu....")

# ----------------CALCULATE EXPENSES BY CATEGORY (from the csv file)----------------


def expenses_by_category(file_name):
    category_totals = {}

    try:
        with open(file_name, "r", newline="") as file:
            reader = csv.DictReader(file)
            for row in reader:
                try:
                    category = row["category"]
                    amount = float(row["amount"])
                except (ValueError, KeyError):
                    continue
                category_totals[category] = category_totals.get(category, 0) + amount
            return category_totals
    except FileNotFoundError:
        return None

# ------------------------PRINT EXPENSES BY CATEGORY--------------------------------


def print_expense_by_category(file_name):
    category_totals = expenses_by_category(file_name)

    if category_totals is None:
        print("File not Found. Cannot calculate expenses by category.\n")
    elif not category_totals:
        print("No expenses recorded yet.\n")
    else:
        table = [[cat, f"${total:.2f}"] for cat, total in category_totals.items()]
        print(tabulate(table, headers=["Category", "Total"], tablefmt="grid"))
        print()
    input("Press Enter to return to the main menu....")

# ---------------------VIEW HIGHEST EXPENSE (from the csv file)---------------------


def highest_expense(file_name):
    max_amount = None
    highest_expense = []
    try:
        with open(file_name, "r", newline="") as file:
            reader = csv.DictReader(file)
            for row in reader:
                try:
                    amount = float(row["amount"])
                except (ValueError, KeyError):
                    continue
                if max_amount is None or amount > max_amount:
                    max_amount = amount
                    highest_expense = [row]
                elif amount == max_amount:
                    highest_expense.append(row)
        if not highest_expense:
            return []
        else:
            return highest_expense
    except FileNotFoundError:
        return None

# ------------------------PRINT HIGHEST EXPENSE --------------------------------


def print_highest_expense(file_name):
    rows = highest_expense(file_name)

    if rows is None:
        print("File not Found. Cannot calculate highest expense.\n")
    elif not rows:
        print("No expenses recorded yet.\n")
    else:
        table = [[r["date"], r["category"], f"${float(r['amount']):.2f}", r["description"]]
                 for r in rows]
        print("Highest expense amount/amounts")
        print(tabulate(table, headers=["Date", "Category",
              "Amount", "Description"], tablefmt="grid"))
        print()
    input("Press Enter to return to the main menu....")

# ------------------VIEW MONTHLY SUMMARY (from the csv file)-------------------


def monthly_summary(file_name, month_input=None):
    summary = {}

    try:
        with open(file_name, "r", newline="") as file:
            reader = csv.DictReader(file)
            for row in reader:
                try:
                    date = row["date"]
                    amount = float(row["amount"])
                    month = date[0:7]
                except (ValueError, KeyError):
                    continue
                if month_input and month != month_input:
                    continue
                else:
                    summary[month] = summary.get(month, 0) + amount
        return summary
    except FileNotFoundError:
        return None

# --------------------------------PRINT MONTHLY SUMMARY--------------------------------


def print_monthly_summary(file_name):
    month_input = input("Month (YYYY-MM) or press Enter for all: ").strip()
    if month_input:
        if len(month_input) != 7 or month_input[4] != "-":
            print("Invalid month. Please make sure the month is of YYYY-MM format")
            return
    summary = monthly_summary(file_name, month_input)

    if summary is None:
        print("File not Found. Cannot calculate monthly summary.")
    elif not summary:
        if month_input:
            print("No expenses found for this month\n")
        else:
            print("No expense recorded yet.\n")
    else:
        table = [[month, f"${total:.2f}"]
                 for month, total in sorted(summary.items())]
        print(tabulate(table, headers=["Month", "Total"], tablefmt="grid"))
        print()
    input("Press Enter to return to the main menu....")

# --------------------------------------MAIN------------------------------------------


def main():
    display_title()
    expense_file = setup_file()

    while True:
        menu()
        choice = get_menu_choice()

        if choice == 6:
            print("Thank You for using the Expense Analyser.\nGoodbye!!")
            break
        if choice == 1:
            add_new_expense(expense_file)
        elif choice == 2:
            print_total_expense(expense_file)
        elif choice == 3:
            print_expense_by_category(expense_file)
        elif choice == 4:
            print_highest_expense(expense_file)
        elif choice == 5:
            print_monthly_summary(expense_file)


if __name__ == "__main__":
    main()
