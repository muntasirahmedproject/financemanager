from models import Transaction

class FinanceManager:
    def __init__(self, filename="transactions.csv"):
        self.filename = filename

    def add_transaction(self, transaction):
        try:
            with open(self.filename, "a") as file:
                file.write(f"{transaction.category},{transaction.description},{transaction.amount}\n")
            print("✅ Transaction saved!")
        except Exception as e:
            print(f"❌ Error saving: {e}")

    def view_transactions(self):
        try:
            with open(self.filename, "r") as file:
                print("\n--- Your Transaction History ---")
                
                total_spent = 0.0
                
                for line in file:
                    print(line.strip())
                    data = line.strip().split(",")
                    if len(data) == 3:
                        amount = float(data[2])
                        total_spent += amount
                
                print("-" * 30)
                print(f"Total Spent: £{total_spent}")
                print("-" * 30)
                
        except FileNotFoundError:
            print("No transactions found yet.")

# --- Refactored Execution Logic ---
def run():
    manager = FinanceManager()
    print("--- Personal Finance Tracker ---")
    
    while True:
        choice = input("\nDo you want to (add/view/exit)? ").lower()
        
        if choice == 'exit':
            print("Goodbye!")
            break
        elif choice == 'view':
            manager.view_transactions()
        elif choice == 'add':
            category = input("Category: ")
            description = input("Description: ")
            amount_input = input("Amount: ")
            
            try:
                valid_amount = float(amount_input)
                new_t = Transaction(description, valid_amount, category)
                manager.add_transaction(new_t)
            except ValueError:
                print("❌ Invalid amount! Please enter a number (e.g., 15 or 15.50).")

# This is the standard Python entry point
if __name__ == "__main__":
    run()