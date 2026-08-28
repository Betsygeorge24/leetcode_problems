#12. Move all zeros to the end of a list.
list1=[12, 0, 44, 55, 0, 2, 5, 32, 0]
list2=[]
for i in list1:
    if i!=0:
            list2=list2+[i]

for i in list1:
    if i==0:
        list2=list2+[i]

print(list2)   

        
    