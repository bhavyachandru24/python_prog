a=input().split()
o=0;r=0;s=0;c=0;w=0
for i in a:
    if i=="W":
        w+=1
        c+=1
    elif i=="Wd" or i=="Nb":
        r+=1
        s+=1
    elif i.isdigit():
        s=s+int(i)
        r+=int(i)
        c+=1
    if c==6:
        o+=1
        print("Over",o,":",r,"runs","Score",s,"/",w)
        c=0
        r=0
if c>0:
    o+=1
    print("Over",o,"(",c,"balls):",r,"runs",", Score",s,"/",w)