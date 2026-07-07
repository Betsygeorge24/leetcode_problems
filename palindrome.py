n=input("enter the string")
rev=''
for i in n:
    rev=i+rev
if rev==n:
    print("palindrome")
else:
    print("not a palindrome")