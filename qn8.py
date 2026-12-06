a=int(input())
b=list(map(int,input().split()))
d=[]
for i in range(1,a):
    if b[i]>b[i-1]:
        d.extend([b[i-1], b[i]])
    elif i>1 and b[i]<b[i-1] :
        break
if len(set(b))==1 or a==1 or len(d)==0:
    print("1","1")
else:
    e=list(set(d))
    print(len(e),b.index(d[0]+1))
    