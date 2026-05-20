cost_price = int(input("Enter cost price: "))
student_category = input("Are you a student? (y/n): ")

# Calculate discount
if student_category == "y":
    if cost_price > 500:
        discount = (cost_price * 10) / 100   # 10% discount
    else:
        discount = (cost_price * 5) / 100    # 5% discount
else:
    if cost_price > 500:
        discount = (cost_price * 8) / 100    # 8% discount
    else:
        discount = (cost_price * 2) / 100    # 2% discount

# Net amount after discount
net = cost_price - discount

# Output
print("Discount Amount:", discount)
print("Net Amount to Pay:", net)