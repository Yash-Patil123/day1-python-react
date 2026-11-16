buy_price = float(input("Enter buy price: "))
sell_price = float(input("Enter sell price: "))
quantity = int(input("Enter quantity: "))

profit_loss = (sell_price - buy_price) * quantity

if profit_loss > 0:
    print(f"Profit of {profit_loss:.2f}")

elif profit_loss < 0:
    print(f"Loss of {abs(profit_loss):.2f}")

else:
    print("No profit, no loss")