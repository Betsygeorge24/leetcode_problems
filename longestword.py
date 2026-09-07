n=str(input("Enter a string: "))
word=n.split()
longest=" "
for i in word:
    if len(i)>len(longest):
        longest=i
print("The longest word is:",longest)