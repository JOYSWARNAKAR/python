order_amount = int(input("Enter order amount (₹): "))


delivery_fee = 0 if order_amount > 300 else 30

print(f"Delivery fee: ₹{delivery_fee}")
print(f"Total payable: ₹{order_amount + delivery_fee}")