a=input()
s=0
d=a.split("1")
c=max(d)
if "0" in a:
    print(len(c),d.index(c)+1,end="")
else:
    print("ALL LIT")