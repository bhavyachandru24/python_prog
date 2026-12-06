a=int(input())
b=input().split()
d=[]
if len(list(set(b)))==a:
    print(*b)
else:
    for i in b:
        if i.lower() not in d:
            d.append(i.lower())
        else:
            d=[]
print(*d)
