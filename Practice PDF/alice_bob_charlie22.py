"""At an auction, Alice, Bob, and Charlie are putting in a bid on an antique.
Alice offers A rupees, Bob offers B rupees , and Charlie offers C rupees (where A, B, and C are distinct). The highest bidder will win the 
auction, in accordance with the regulations of the event. Determine the auction winner."""

a = int(input("Enter the amount Alice has offered: "))
b = int(input("Enter the amount Bob has offered:  "))
c = int(input("Enter the amount Charlie has offered: "))
 
if a > b and a > c:
    print("Winner is Alice")
elif b > a and b > c:
    print('Winner is Bob ')
else:
    print("Charlie is the winner ")  