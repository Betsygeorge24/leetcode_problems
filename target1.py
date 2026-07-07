#Given an array of integers nums and an integer target, return indices of the two numbers such that they add up to target.
list1=[2,7,11,15]
target=9
dup=[]
for i in list1:
    for j in list1:
        if i+j==target:
            print(list1.index(i),list1.index(j))
            dup=[i,j]
            list1.remove(i)
            list1.remove(j) 
            
