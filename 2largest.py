list1=[12,44,55,2,5,32]
largest=list1[0]
second=list1[0]
for i in list1:
    if i>largest:
            
            second=largest
            largest=i
    elif i>second and i!=largest:
     second=i
            
print(second)
