list1=[12,44,55,2,5,32,2,44]
dup=[]
for i in list1:
     if i not in dup:
          dup=dup+[i]
print(dup)

