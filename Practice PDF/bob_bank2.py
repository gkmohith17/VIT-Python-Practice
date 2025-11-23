w=int(input("Enter Bob's account balance: "))
x=int(input("Enter the amount deposited by his office: "))
y=int(input("enter the amount that bank removes as charges: "))
z=int(input("Enter the number of months: "))
balance=0
for i in range(z):
    extra=x-y
    balance=balance+extra
print("The final balance is: ",balance+w)