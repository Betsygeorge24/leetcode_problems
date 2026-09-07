n=str(input("Enter a string: "))
word='a,e,i,o,u,A,E,I,O,U'
count=0
for i in n:
    if i in word:
        count+=1
print(count)