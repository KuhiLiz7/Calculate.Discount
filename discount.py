def calculate_discount(price, discount_percent):
    if 20 <= discount_percent <= 100:
        discount_amount = price * (discount_percent / 100)
        final_price = price - discount_amount
        return final_price
    else:
        return price


# Prompt user for price
price = float(input("Enter the original price of the item: "))

while True:
    discount_percent = float(input("Enter the discount percentage: "))
    if discount_percent > 100:
        print("Invalid Percentage! Enter a value less than or equal to 100.")
    elif discount_percent < 0:
        print("Invalid Percentage! Enter a value greater than or equal to 0.")
    else:
        break   # valid input → exit loop

final_price = calculate_discount(price, discount_percent)

if discount_percent >= 20 and discount_percent <= 100:
    print(f"Discount applied! Final price: ${final_price:.2f}")
elif discount_percent >100:
    print(f"Invalid Percentage! Enter correct value:")
else:
    final_price = price
    print(f"No discount applied. Original price: ${final_price:.2f}")

