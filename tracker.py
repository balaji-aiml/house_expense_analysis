import analysis as a

while True:
    print("\nExpense Analysis Menu:")
    print("1. Yearly Expenses by Category")
    print("2. Total Expenses by Category")
    print("3. Monthly Expenses by Category")
    print("4. Weekly Expenses by Category")
    print("5. Daily Expenses by Category")
    print("6. Expenses by Category in Date Range")
    print("7. Exit")

    choice = input("Enter your choice (1-7): ")

    if choice == '1':
        year = int(input("Enter the year (YYYY): "))
        a.yearly_expenses_by_category(year)
    elif choice == '2':
        a.total_expenses_by_category()
    elif choice == '3':
        year = int(input("Enter the year (YYYY): "))
        month = int(input("Enter the month (1-12): "))
        a.monthly_expenses_by_category(year, month)
    elif choice == '4':
        year = int(input("Enter the year (YYYY): "))
        week = int(input("Enter the week number (1-52): "))
        a.weekly_expenses_by_category(year, week)
    elif choice == '5':
        year = int(input("Enter the year (YYYY): "))
        month = int(input("Enter the month (1-12): "))
        day = int(input("Enter the day (1-31): "))
        a.daily_expenses_by_category(year, month, day)
    elif choice == '6':
        start_date = input("Enter the start date (YYYY-MM-DD): ")
        end_date = input("Enter the end date (YYYY-MM-DD): ")
        a.expenses_by_category_in_date_range(start_date, end_date)
    elif choice == '7':
        print("Exiting the program.")
        break
    else:
        print("Invalid choice. Please try again.")