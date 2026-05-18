expenses = []

while True:

    print("\n1. Add Expense")
    print("2. View Expenses")
    print("3. Exit")

    choice = input("Enter choice: ")

    if choice == "1":

        category = input("Enter category: ")
        amount = float(input("Enter amount: "))

        expense = {
            "category": category,
            "amount": amount
        }

        expenses.append(expense)

        print("Expense Added!")

    elif choice == "2":

        print("\nYour Expenses:")

        total = 0

        for expense in expenses:
            print(expense["category"], "-", expense["amount"])
            total += expense["amount"]

        print("Total Spending:", total)

    elif choice == "3":
        break

    else:
        print("Invalid Choice")