n=int(input("enter the number"))
temp=n
sum=0
while temp>0:
    digit=temp%10   # to get the last digit
    sum+=digit**3   # to get the cube of the digit and add it to the sum
    temp//=10      # to remove the last digit
if sum==n:
    print("armstrong")  #  
else:   print("not armstrong")