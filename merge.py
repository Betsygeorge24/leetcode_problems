list1 = [12, 44, 55, 2, 5, 32, 2, 44]
list2 = [32, 2, 2, 44, 44]
list3 = list1 + list2
duplicate = []
for i in list1:
    for j in list2:
        if i not in duplicate:
            duplicate=duplicate+[i]
        
print(duplicate)
