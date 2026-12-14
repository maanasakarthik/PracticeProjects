products = {"laptop": 45000, "headphones": 1500, "mouse": 600, "keyboard": 1200, "usb cable": 300}
cart = {}
print("Available Products:")
for item, price in products.items():
    print(f"-{item}: ₹{price}")
while True:
    choice = input("\nEnter product name to add to cart ( or 'done' to finish: )").strip().lower()
    if choice == "done":
        break
    elif choice in products:
        cart[choice] = cart.get(choice, 0) + products[choice]
    else:
        print("Product not found. Please select from available list.")

total_bill = sum(cart.values())

print("\n===Bill Summary===")
print(f"Total Payment: ₹{total_bill:.2f}")