"""In VIT there were initially X students in Chennai, out of which Y student graduated from VIT and Z student joined as freshers.
Determine the final students in thousands."""
x=int(input("Enter the number of students in VIT: "))
y=int(input("Enter the number of students graduated from VIT: "))
z=int(input("Enter the number of students joined as freshers: "))
print("Final students in VIT:",x-y+z)