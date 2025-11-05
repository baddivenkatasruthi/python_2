a=int(input("Enter a:"))
s=0
for i in range(1,a):
    if a%i ==0:
        s=s+i
if s==a:
    print("Perfect number")
else:
    print("Not Perfect number")
        
