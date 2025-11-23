'''Bob has X rupees and goes to a market. The cost of apples is Rs. A per kg and the cost of oranges is Rs. B per kg. Determine whether he can 
buy at least 1 kg each of apples and oranges. '''
x=int(input("Amount Bob has:"))
a=int(input("Enter the cost of apple per kg: "))
b=int(input("Enter the cost of orange per kg: "))
if x >= (a+b):
    print("Can buy atleast one kg of apples and oranges")
else:
    print("Cant buy even one kg of fruits")
