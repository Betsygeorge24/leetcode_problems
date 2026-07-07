list2 = [32, 2, 2, 44, 44]
list1 = [12, 44, 55, 2, 5, 32, 2, 44]
list3=[]
for i in list1:
    for j in list2:
        if i == j and i not in list3:
            list3=list3+[i]
print(list3)

