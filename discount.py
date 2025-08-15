price = float(input("Enter the price of the item: "))
discount = float(input("Enter the discount percentage: "))
def calculate_discount(price, discount):
    if discount < 20:
        return price  
    elif discount < 100:
        return price * (1 - discount / 100)
    else:
        return 0
discount_price = calculate_discount(price, discount)
print(f"The final price after discount is: {discount_price:.2f}")