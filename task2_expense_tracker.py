def display_expenses(expenses, total):
    """Display all recorded expenses and the total amount spent."""
    print("\n========== EXPENSE SUMMARY ==========")

    if expenses:
        for index, expense in enumerate(expenses, start=1):
            print(f"Expense {index}: ${expense:.2f}")

        print("-------------------------------------")
        print(f"Total Spent: ${total:.2f}")
    else:
        print("No expenses were recorded.")

    print("=====================================")


def main():
    """Run the Expense Tracker application."""
    expenses = []
    total = 0.0

    print("=====================================")
    print("          EXPENSE TRACKER")
    print("=====================================")

    while True:
        user_input = input(
            "\nEnter an expense amount "
            "(or type 'done' to finish): "
        ).strip()

        if user_input.lower() == "done":
            break

        try:
            expense = float(user_input)

            if expense < 0:
                print("Expense cannot be negative. Please try again.")
                continue

            expenses.append(expense)

            # Accumulator: add the new expense to the running total.
            total = total + expense

            print(f"Expense added successfully: ${expense:.2f}")

        except ValueError:
            print("Invalid input. Please enter a valid number.")

    display_expenses(expenses, total)

    print("\nProgram completed successfully.")


if __name__ == "__main__":
    main()