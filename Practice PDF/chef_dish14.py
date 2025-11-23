"""Chef is preparing a dish with just two ingredients. He contains four elements with tastes of A, B, C, and D, respectively. The first ingredient 
can be either A or B, while the second ingredient can be either C or D.The combined flavour of a dish's ingredients determines how tasty it is. 
Find the food that the chef can make that is as tasty as it possibly can be."""

a=int(input("Enter the tastiness of a: "))
b=int(input("Enter the tastiness of b: "))
c=int(input("Enter the tastiness of c: "))
d=int(input("Enter the tastiness of d: "))
s1=a+c
s2=a+d
s3=b+c
s4=b+d
r=max(s1,s2,s3,s4)
print("The highest tastiness is ",r)