a=int(input())
d=[]
c=0
for i in range(a):
    n=input().split()
    d.append(n)
for i in d:
    f=0
    x=int(i[2])-int(i[1])
    if x>=15 and x<=21: 
        f=f+((x-14)*2)
        c=c+f
    elif x>=22:
        s=(x-21)
        f=f+14
        f=f+(s*5)
        if f<=100:
            f=f
            c=c+f
        else:
            f=100
            c=c+f
    elif x<15:
        f=0
    if x<0:
        print(i[0],":","INVALID")
        continue
    print(i[0],":",x,"days,","fine",f)
else:
    print("collected:",c)
