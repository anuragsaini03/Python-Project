from datetime import datetime

class Transaction:
    def __init__(self, date, description, amount, transaction_type):
        self.date = date
        self.description = description
        self.amount = float(amount)
        self.type = transaction_type.strip().lower()

    def __str__(self):
        return f"[{self.date}] {self.description}: ${self.amount:.2f} ({self.type.capitalize()})"


class Budget:
    def __init__(self):
        self.transactions = []

    def add_transaction(self, transaction):
        self.transactions.append(transaction)
        print(f"Successfully added: {transaction.description}")

    def calculate_income(self):
        return sum(t.amount for t in self.transactions if t.type == 'income')
    
    def calculate_expenses(self):
        return sum(t.amount for t in self.transactions if t.type == 'expense')
    
    def calculate_savings(self):
        return self.calculate_income() - self.calculate_expenses()
    
    def view_summary(self):
        print("\n--- BUDGET SUMMARY ---")
        print(f"Total Income:   ₹{self.calculate_income():.2f}") #I've transformer pro keyboard
        print(f"Total Expenses: ₹{self.calculate_expenses():.2f}") #Which has a special feature
        print(f"Net Savings:    ₹{self.calculate_savings():.2f}") # Alt + Ctrl + 4 = ₹
        print("----------------------")

    def view_all_transactions(self):
        if not self.transactions:
            print("\nNo transactions recorded yet!")
            return
        
        print("\n--- ALL TRANSACTIONS ---")
        for idx, t in enumerate(self.transactions, start=1):
            print(f"{idx}. {t}")
        print("------------------------")


#Terminal Menu
def main():
    tracker = Budget()

    while True:
        print("\n===== BUDGET TRACKER =====")
        print("1. View Transactions")
        print("2. Add Income")
        print("3. Add Expense")
        print("4. View Financial Summary")
        print("5. Exit")
        
        choice = input("Choose an option (1-5): ").strip()

        if choice == "1":
            tracker.view_all_transactions()
        
        elif choice in ("2", "3"):
            t_type = "income" if choice == "2" else "expense"
            
            description = input(f"Enter {t_type} description: ").strip()
            try:
                amount = float(input(f"Enter {t_type} amount: $"))
                if amount <= 0:
                    print("Amount must be greater than 0.")
                    continue
            except ValueError:
                print("Invalid number format. Please enter a numeric value.")
                continue
            
            #date
            date_str = datetime.now().strftime("%Y-%m-%d")
            
            new_transaction = Transaction(date_str, description, amount, t_type)
            tracker.add_transaction(new_transaction)
            
        elif choice == "4":
            tracker.view_summary()
            
        elif choice == "5":
            print("Goodbye! Stay financially smart!")
            break
        else:
            print("Invalid choice, please select 1-5.")

if __name__ == "__main__":
    main()