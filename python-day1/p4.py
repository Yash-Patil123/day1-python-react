stock_price=[1500, 1520, 1490, 1535, 1510]
n=len(stock_price)

sum=0
for i in range(n):
    print(f"Day {i+1}: {stock_price[i]}")
    sum+=stock_price[i]


highest=stock_price[0]
lowest=stock_price[0]
for i in range(1,n):
    if(highest < stock_price[i]):
        highest=stock_price[i]
    if(lowest > stock_price[i]):
        lowest=stock_price[i]

print(f'highest price:{highest}')
print(f'lowest price:{lowest}')
print(f'avg price:{sum/n}')