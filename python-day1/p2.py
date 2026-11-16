symbol=input("enter the symbol:")
quantity=int(input("enter the quantity:"))
price=int(input("enter the price per share:"))
trade_value = quantity * price
brokerage=trade_value*0.1/100
total=trade_value+brokerage
#showing symbol, quantity, price, trade value, brokerage and total amount (trade value + brokerage).
print(f'summary -- symbol:{symbol} , quantity:{quantity} , price per share: {price}, trade value:{trade_value} , brokerage:{brokerage} , total amount={total}')