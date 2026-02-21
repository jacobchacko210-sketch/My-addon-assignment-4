class Mobile:
    def __init__(self, brand, model, price):
        self.brand = brand
        self.model = model
        self.price = price

    def apply_discount(self, discount_amount):
        if 0 < discount_amount < self.price:
            self.price -= discount_amount
            print(f"✅ Success! ${discount_amount:,.2f} discount applied.")
        elif discount_amount >= self.price:
            print("❌ Error: Discount cannot be greater than or equal to the phone's price.")
        else:
            print("❌ Error: Discount amount must be a positive number.")

    def display_mobile(self):
        print("\n" + "-"*30)
        print(f"📱 Brand: {self.brand}")
        print(f"📌 Model: {self.model}")
        print(f"💰 Price: ${self.price:,.2f}")
        print("-" * 30 + "\n")
inventory = [
    Mobile("Apple", "iPhone 15 Pro Max", 1199.00),
    Mobile("Apple", "iPhone 15 Pro", 999.00),
    Mobile("Apple", "iPhone 15", 799.00),
    Mobile("Samsung", "Galaxy S24 Ultra", 1299.00),
    Mobile("Samsung", "Galaxy S24+", 999.00),
    Mobile("Samsung", "Galaxy S24", 799.00),
    Mobile("Samsung", "Galaxy A54", 449.00),
    Mobile("Google", "Pixel 8 Pro", 999.00),
    Mobile("Google", "Pixel 8", 699.00),
    Mobile("Google", "Pixel 7a", 499.00),
    Mobile("OnePlus", "12", 799.00),
    Mobile("OnePlus", "12R", 499.00),
    Mobile("Motorola", "Edge+", 799.00),
    Mobile("Motorola", "Moto G Power", 299.00),
    Mobile("Nothing", "Phone (2)", 599.00)
]

print("Welcome to the Python Mobile Store!")

while True:
    print("\n--- Available Phones ---")
    for index, phone in enumerate(inventory):
        print(f"{index + 1}. {phone.brand} {phone.model} - ${phone.price:,.2f}")
    
    print("0. Exit Store")
    
    try:
        choice = int(input("\nEnter the number of the phone you want to view (0-15): "))
        
        if choice == 0:
            print("Thank you for visiting! Goodbye.")
            break
            
        elif 1 <= choice <= 15:
            selected_phone = inventory[choice - 1]
            
            print("\nYou selected:")
            selected_phone.display_mobile()
            
            apply_disc = input("Do you have a discount amount to apply? (y/n): ").lower()
            if apply_disc == 'y':
                try:
                    discount = float(input("Enter discount amount: $"))
                    selected_phone.apply_discount(discount)
                    
                    print("Updated Details:")
                    selected_phone.display_mobile()
                except ValueError:
                    print("❌ Invalid discount amount entered.")
                    
        else:
            print("❌ Invalid selection. Please choose a number between 0 and 15.")
            
    except ValueError:
        print("❌ Invalid input. Please enter a number.")