principal_amount=int(input("enter the principal amount:"))
rate=int(input("enter the rate of interest:"))
years=int(input("enter the no. of years:"))
interest=(principal_amount*rate*years)/100
total_amount=principal_amount+interest
print(f'interest:{interest}')
print(f"total amount:{total_amount}")
