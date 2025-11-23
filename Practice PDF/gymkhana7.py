"""Chef at Gymkhana enjoys burgers and has decided to make as many as possible. Chef has ‘A’ patties and ‘B’ Buns on hand. Chef will need 1 
patty and 1 bun to make 1 burger. Determine the maximum number of burgers Chef can make. """
a=int(input("Enter the number of patties: "))
b=int(input("Enter the number of buns: "))
if a>b:
    print("The number of burgers are:",b)
elif a<b:
    print("The number of burgers are: ",a)
elif a==b:
    print("The number of burgers are:",a)
