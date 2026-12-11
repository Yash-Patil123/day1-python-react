
trades = [
    {"symbol": "INFY", "side": "BUY", "quantity": 10, "price": 1500},
    {"symbol": "TCS", "side": "BUY", "quantity": 5, "price": 3800},
    {"symbol": "INFY", "side": "SELL", "quantity": 4, "price": 1550},
    {"symbol": "WIPRO", "side": "BUY", "quantity": 20, "price": 450},
    {"symbol": "TCS", "side": "SELL", "quantity": 2, "price": 3900},
]


def calculate_holdings(trades):
    holdings = {}

    for trade in trades:
        symbol = trade["symbol"]
        quantity = trade["quantity"]
        side = trade["side"]

        if side == "BUY":
            holdings[symbol] = holdings.get(symbol, 0) + quantity

        elif side == "SELL":
            holdings[symbol] = holdings.get(symbol, 0) - quantity

    return holdings

def calculate_invested(trades):
    invested = {}

    for trade in trades:
        if trade["side"] == "BUY":
            symbol = trade["symbol"]
            quantity = trade["quantity"]
            price = trade["price"]

            value = quantity * price

            invested[symbol] = invested.get(symbol, 0) + value

    return invested

def calculate_average_price(trades):
    invested = calculate_invested(trades)
    buy_quantities = {}

    for trade in trades:
        if trade["side"] == "BUY":
            symbol = trade["symbol"]
            quantity = trade["quantity"]

            buy_quantities[symbol] = buy_quantities.get(symbol, 0) + quantity

    average_price = {}

    for symbol in invested:
        average_price[symbol] = invested[symbol] / buy_quantities[symbol]

    return average_price

def show_holdings(trades):
    holdings = calculate_holdings(trades)
    average_price = calculate_average_price(trades)

    print("\nSymbol\tQuantity\tAverage Buy Price")

    for symbol, quantity in holdings.items():
        if quantity != 0:
            print(f"{symbol}\t{quantity}\t\t{average_price[symbol]:.2f}")

def add_trade(trades):
    symbol = input("Enter stock symbol: ").strip().upper()
    side = input("Enter side (BUY/SELL): ").strip().upper()

    if not symbol:
        print("Stock symbol cannot be empty!")
        return

    if side not in ["BUY", "SELL"]:
        print("Invalid trade side!")
        return

    try:
        quantity = int(input("Enter quantity: "))
        price = float(input("Enter price: "))
    except ValueError:
        print("Please enter valid numbers!")
        return

    if quantity <= 0:
        print("Quantity must be greater than zero!")
        return

    if price <= 0:
        print("Price must be greater than zero!")
        return

    if side == "SELL":
        holdings = calculate_holdings(trades)

        if quantity > holdings.get(symbol, 0):
            print("Insufficient holdings!")
            return

    new_trade = {
        "symbol": symbol,
        "side": side,
        "quantity": quantity,
        "price": price
    }

    trades.append(new_trade)
    print("Trade added successfully!")

while True:
    print("\n===== PORTFOLIO MANAGER =====")
    print("1. Show Holdings")
    print("2. Add a Trade")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        show_holdings(trades)

    elif choice == "2":
        add_trade(trades)
        show_holdings(trades)

    elif choice == "3":
        print("Exiting Portfolio Manager...")
        break

    else:
        print("Invalid choice! Try again.")