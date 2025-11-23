"""Alice and Bob are such close friends, they always share the food equally.
Bob has chocolates A, while Alice has B. Check to see if Alice and Bob can divide the chocolates equally between them.
The breaking of a chocolate into more than one piece is prohibited.
There must be no chocolate leftover from the distribution."""

a = int(input("Enter number of chocolates Bob has: "))
b = int(input("Enter number of chocolates Alice has: "))
if a == b:
    print("Yes, Bob and Alice can divide equally")
else:
    print("No they cannot")