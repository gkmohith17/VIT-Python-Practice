"""Peter is carrying a string S. Peter is Happy if the string contains a contiguous substring with a length strictly greater than 2 and all of its 
characters being vowels.Determine whether or not Peter is Happy or Sad.The vowels in the English alphabet are a, e, i, o, and u.Input 
FormatEach test case contains of a single line of input, a string S.
Output FormatFor each test case, if peter is happy, print HAPPY else print SAD.
Input
aeiou
abxy
aebcdefghij
Abcdeeafg

Output:
Happy
Sad
Sad
Happy"""

st=input()
count=0
for letters in st:
    if letters == 'e'or letters == 'a' or letters == 'i'or letters == 'o'or letters == 'u' or letters == 'A' or letters == 'E' or letters == 'I' or letters == 'O' or letters == 'U' :
        count+=1
if len(st)==count:
    print("Happy")
else:
    print("Sad")
