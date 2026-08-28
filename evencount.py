list1=[12,44,55,2,5,32]
even=0
event=[]
for i in list1:
    if i%2==0 and i not in event:
        even=even+1
        event =event+[i]
print(even,event)