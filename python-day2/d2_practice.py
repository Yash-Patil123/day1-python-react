watchlist=["tcs", "wipro","infy" ]
watchlist.append("capgemini")
print(watchlist)
watchlist.remove("capgemini")
print(watchlist)
print("Total stocks:", len(watchlist))
print("First stock:", watchlist[0])
print("Last stock:", watchlist[-1])
print("Sorted watchlist:", sorted(watchlist))
print(watchlist)
watchlist=sorted(watchlist)
print(watchlist)
print("-----------------------------------")
#tuples
trade=("infy", "buy",10,5000)
print(trade)
# for i in range(0,len(trade)):
#     print(trade[i])

symbol , side , quantity ,price=trade
print(quantity)

#set
symbols = {"INFY", "TCS", "INFY", "WIPRO"}


print(symbols)
symbols.add("ITC")
symbols.remove("TCS")

print(symbols)

#dictionary
stock={"symbol":"INFY","quantity":10}
print(stock["symbol"])
stock["price"]=110 #same syntax for updating
print(stock)

stock.pop("quantity")
stock.get("quantity")
print(stock)
print(stock.get("quantity","Unknown"))
print(stock.items())
for key,value in stock.items():
    print(key,":",value)

#Normal for loop
prices = [1500, 1520, 1490]
with_tax = []
# for p in prices:
#     with_tax.append(p * 1.18)
# print(with_tax)



#The same operation using list comprehension:
with_tax=[p*1.18 for p in prices]
print(with_tax)

expensive=[]
# for p in prices:        this is normal way
#     if p>1500:
#         expensive.append(p)

# print(expensive)

expensive=[p for p in prices if p>1500]
print(expensive)


trades = [
    {"symbol": "INFY", "quantity": 10, "price": 1500},
    {"symbol": "TCS", "quantity": 5, "price": 3800}
]
#here dictionary is created
values = {
    t["symbol"]: t["quantity"] * t["price"]
    for t in trades
}

print(values)

sorted_trades = sorted(trades, key=lambda t: t["price"], reverse=True)
print(sorted_trades)