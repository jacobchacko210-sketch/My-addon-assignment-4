class BankAccount:
    def __init__(self, holder_name, account_number, balance):
        self.holder_name = holder_name
        self.account_number = account_number
        self.balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            print(f"✅ Successfully deposited ${amount:.2f}.")
        else:
            print("❌ Error: Deposit amount must be positive.")

    def withdraw(self, amount):
        if amount > self.balance:
            print(f"❌ Insufficient funds! Balance is only ${self.balance:.2f}.")
        elif amount <= 0:
            print("❌ Error: Withdrawal amount must be positive.")
        else:
            self.balance -= amount
            print(f"✅ Successfully withdrew ${amount:.2f}.")

    def display_balance(self):
        print("\n" + "="*25)
        print(f"HOLDER:  {self.holder_name}")
        print(f"ACCOUNT: {self.account_number}")
        print(f"BALANCE: ${self.balance:.2f}")
        print("="*25 + "\n")
my_account = BankAccount("Alex Rivera", "987654321", 1000.00)

while True:
    print("--- BANK MENU ---")
    print("1. Deposit Money")
    print("2. Withdraw Money")
    print("3. Check Balance")
    print("4. Exit")
    
    choice = input("Select an option (1-4): ")

    if choice == '1':
        try:
            amt = float(input("Enter amount to deposit: "))
            my_account.deposit(amt)
        except ValueError:
            print("Invalid input! Please enter a number.")

    elif choice == '2':
        try:
            amt = float(input("Enter amount to withdraw: "))
            my_account.withdraw(amt)
        except ValueError:
            print("Invalid input! Please enter a number.")

    elif choice == '3':
        my_account.display_balance()

    elif choice == '4':
        print("Thank you for using our bank. Goodbye!")
        break

    else:
        print("Invalid choice. Please try again.")