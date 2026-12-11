

#level 2
trades = [
    {"symbol": "INFY", "side": "BUY", "quantity": 10, "price": 1500},
    {"symbol": "TCS", "side": "BUY", "quantity": 5, "price": 3800},
    {"symbol": "INFY", "side": "SELL", "quantity": 4, "price": 1550},
    {"symbol": "WIPRO", "side": "BUY", "quantity": 20, "price": 450},
    {"symbol": "TCS", "side": "SELL", "quantity": 2, "price": 3900}
]

def total_value(trades,side):
    total=0
    for t in trades:
        if(t["side"]==side):
            total+=t["quantity"]*t["price"]
    return total



#find highest value
def highest_value_trade(trades):
    return max(trades , key= lambda t:t["quantity"]*t["price"])


highest=highest_value_trade(trades)


def unique_symbols(trades):
    symbols=set()
    for trade in trades:
        symbols.add(trade["symbol"])
    symbols=sorted(symbols)
    return symbols



#list of BUY trades only
buy_trades=[trade for trade in trades if trade["side"]=="BUY"]
print("buy trades are:")


#trades sorted through trade value
sorted_trades=sorted(trades, key = lambda t: t["quantity"]*t["price"],reverse=True)


print("Total BUY value:", total_value(trades, "BUY"))
print("Total SELL value:", total_value(trades, "SELL"))

highest = highest_value_trade(trades)

print(
    "Highest value trade:",
    highest["symbol"],
    highest["side"],
    highest["quantity"] * highest["price"]
)

print("Unique symbols:", unique_symbols(trades))

print("\nBUY trades:")
for trade in buy_trades:
    print(trade)

print("\nTrades sorted by value:")
for trade in sorted_trades:
    value = trade["quantity"] * trade["price"]
    print(trade["symbol"], trade["side"], "Value:", value)
