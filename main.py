def show_goal_menu():
    print("\n=== Savings Goal Tracker ===")
    print("1. Add Savings")
    print("2. Withdraw from Savings")
    print("3. View Goal Progress")
    print("4. View Activity History")
    print("5. Exit")


def display_progress(goal_name, target_amount, current_saved):
    remaining = max(0.0, target_amount - current_saved)
    progress_pct = min(100.0, (current_saved / target_amount) * 100) if target_amount > 0 else 0.0

    print("\n--- Goal Progress ---")
    print(f"Goal           : {goal_name}")
    print(f"Target Amount  : {target_amount:.2f}")
    print(f"Saved So Far   : {current_saved:.2f}")
    print(f"Remaining      : {remaining:.2f}")
    print(f"Completion     : {progress_pct:.1f}%")

    if current_saved >= target_amount:
        print("Status         : Goal achieved!")


def savings_goal_tracker():
    print("\n=== Setup Your Savings Goal ===")
    goal_name = input("Enter your savings goal name (e.g., Laptop Fund): ").strip()
    if not goal_name:
        goal_name = "Savings Goal"

    while True:
        try:
            target_amount = float(input("Enter target savings amount: "))
            if target_amount > 0:
                break
            print("Target amount must be greater than 0.\n")
        except ValueError:
            print("Invalid input! Please enter a numeric value.\n")

    current_saved = 0.0
    history = [f"Goal created: '{goal_name}' with target {target_amount:.2f}"]

    while True:
        show_goal_menu()
        choice = input("Enter your choice (1-5): ").strip()

        if choice == "1":
            try:
                amount = float(input("Enter amount to add: "))
                if amount <= 0:
                    print("Amount must be greater than 0.\n")
                    continue
            except ValueError:
                print("Invalid input! Please enter a valid number.\n")
                continue

            current_saved += amount
            history.append(f"Added: +{amount:.2f} | Total Saved: {current_saved:.2f}")
            print(f"Added {amount:.2f}. Current Saved: {current_saved:.2f}")
            if current_saved >= target_amount:
                print(f"Congratulations! You reached your target for '{goal_name}'.")

        elif choice == "2":
            try:
                amount = float(input("Enter amount to withdraw: "))
                if amount <= 0:
                    print("Amount must be greater than 0.\n")
                    continue
                if amount > current_saved:
                    print("Cannot withdraw more than current saved amount!\n")
                    continue
            except ValueError:
                print("Invalid input! Please enter a valid number.\n")
                continue

            current_saved -= amount
            history.append(f"Withdrew: -{amount:.2f} | Total Saved: {current_saved:.2f}")
            print(f"Withdrew {amount:.2f}. Current Saved: {current_saved:.2f}")

        elif choice == "3":
            display_progress(goal_name, target_amount, current_saved)

        elif choice == "4":
            print("\n--- Activity History ---")
            for entry in history:
                print(f"- {entry}")

        elif choice == "5":
            print("Exiting Savings Goal Tracker. Great job staying consistent!")
            break

        else:
            print("Invalid choice! Please select an option from 1 to 5.")


if __name__ == "__main__":
    savings_goal_tracker()
