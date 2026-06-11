expenses = []

while True:
    print("\n----- Expense Tracker -----")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        name = input("Enter expense name: ")
        amount = float(input("Enter amount: "))
        expenses.append([name, amount])
        print("Expense added successfully!")

    elif choice == "2":
        print("\nExpenses:")
        total = 0

        for item in expenses:
            print(item[0], "-", item[1])
            total += item[1]

        print("Total Spending =", total)

    elif choice == "3":
        print("Thank you!")
        break

    else:
        print("Invalid choice!")