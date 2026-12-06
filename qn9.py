a=int(input())
b=list(map(int,input().split()))
c=[]
p=0
for i in b:
    if i<=0 or i>a:
         p+=1
    if i>0 and i<=a and i in c:
        p+=1
    elif i>0 and i<=a and i not in c:
        c.append(i)
x=[]
for i in range(1,a+1):
    if i not in c:
        x.append(i)
print("Absent:",*x)
print("Proxy:",p)