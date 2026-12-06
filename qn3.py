a=int(input())
l=[]
for i in range(a):
    b=input()
    l.append(b)
for d in l:
    c=0
    flag=True
    while(flag):
        if d=="999999":
            c+=1
            d="000000"
        else:
            c+=1
            s=str(int(d)+1)
            d="0"*(6-len(s))+s
        if d==d[::-1]:
            flag=False
            print(d,c)