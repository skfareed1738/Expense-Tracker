expenses = []

print("=================================")
print("      EXPENSE TRACKER")
print("      By Shaik Fareed")
print("=================================")

while True:
    print("\n=================================")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Highest Expense")
    print("4. Exit")
    print("=================================")

    choice = input("Enter your choice: ")

    if choice == "1":
        name = input("Enter expense name: ")
        category = input("Enter category (Food/Travel/Shopping/etc): ")
        amount = float(input("Enter amount: "))

        expenses.append([name, category, amount])
        print("✅ Expense added successfully!")

    elif choice == "2":
        if len(expenses) == 0:
            print("No expenses added yet.")
        else:
            print("\n----- Expense List -----")
            total = 0

            for item in expenses:
                print("Name:", item[0])
                print("Category:", item[1])
                print("Amount:", item[2])
                print("------------------")
                total += item[2]

            print("Total Expenses:", len(expenses))
            print("Total Spending:", total)

    elif choice == "3":
        if len(expenses) == 0:
            print("No expenses available.")
        else:
            highest = expenses[0]

            for item in expenses:
                if item[2] > highest[2]:
                    highest = item

            print("\n💰 Highest Expense")
            print("Name:", highest[0])
            print("Category:", highest[1])
            print("Amount:", highest[2])

    elif choice == "4":
        print("Thank you for using Expense Tracker!")
        break

    else:
        print("❌ Invalid choice. Please try again.")
