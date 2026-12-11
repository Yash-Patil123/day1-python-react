# Day 2 - Level 1: Watchlist Manager

# 1. Create the watchlist
watchlist = ["INFY", "TCS", "WIPRO", "HDFCBANK"]

# 2. Add two stocks
watchlist.append("ITC")
watchlist.append("RELIANCE")

# 3. Remove WIPRO
watchlist.remove("WIPRO")

# 4. Display watchlist information
print("Total stocks:", len(watchlist))
print("First stock:", watchlist[0])
print("Last stock:", watchlist[-1])
print("Sorted watchlist:", sorted(watchlist))

# 5. Search for a stock
symbol = input("Enter a stock symbol to search: ").upper()

if symbol in watchlist:
    print(symbol, "is present in the watchlist")
else:
    print(symbol, "is not present in the watchlist")

# 6. Create a set to remove duplicates
unique_stocks = set(watchlist + ["INFY"])

print("Original watchlist:", watchlist)
print("Watchlist without duplicates:", unique_stocks)
