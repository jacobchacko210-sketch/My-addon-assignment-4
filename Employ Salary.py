class Employee:
    def __init__(self, name, employee_id, salary):
        self.name = name
        self.employee_id = employee_id
        self.salary = salary
    def increase_salary(self, amount):
        if amount > 0:
            self.salary += amount
            print(f"✅ Salary increased by ${amount:,.2f}. New Salary: ${self.salary:,.2f}")
        else:
            print("❌ Error: Increase amount must be a positive number.")
    def display_details(self):
        print("\n--- Employee Record ---")
        print(f"Name: {self.name}")
        print(f"Employee ID: {self.employee_id}")
        print(f"Current Salary: ${self.salary:,.2f}")
        print("------------------------\n")
emp1 = Employee("Jordan Smith", "EMP-402", 55000)
while True:
    print("\n--- HR MANAGEMENT MENU ---")
    print("1. Increase Salary")
    print("2. Show Employee Details")
    print("3. Exit")
    
    choice = input("Select an option (1-3): ")
    if choice == '1':
        try:
            amt = float(input("Enter the raise amount: $"))
            emp1.increase_salary(amt)
        except ValueError:
            print("❌ Invalid input! Please enter a numeric value without commas.")
    elif choice == '2':
        emp1.display_details()
    elif choice == '3':
        print("Exiting HR system. Have a great day!")
        break
    else:
        print("❌ Invalid choice. Please select 1, 2, or 3.")