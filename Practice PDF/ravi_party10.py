"""Ravi has a party for his pals arranged. Ravi brought X Rupees with him and was certain that this would be plenty to cover the cost. The waiter 
delivered a Y rupee bill at the conclusion. Print "YES" if Ravi has enough cash to cover the tab, or "NO" if he has to borrow from a friend and 
risk hurting that friend's feelings"""
x=int(input("Enter Ravi balance has: "))
y=int(input("Enter the bill waiter has given: "))
if x >= y:
    print("Yes")
else:
    print("No")