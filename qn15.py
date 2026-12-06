a=input().split()
y=""
w="TCSVPtcsvp"
for i in a:
    if i not in y:
        y+=i
c=0
s=0
for i in y:
    if i=="T" or i=="t":
        d=a.count(i)
        print("Tea","x",d,"=",d*10)
        s+=d*10
    if i=="C" or i=="c":
        d=a.count(i)
        print("Coffee","x",d,"=",d*15)
        s+=d*15
    if i=="S" or i=="s":
        d=a.count(i)
        print("Samosa","x",d,"=",d*12)
        s+=d*12
    if i=="V" or i=="v":
        d=a.count(i)
        print("Vada","x",d,"=",d*8)
        s+=d*8
    if i=="P" or i=="p":
        d=a.count(i)
        print("Puff","x",d,"=",d*20)
        s+=d*20
for i in a:
    if i not in w:
        c+=1
print("Invalid code: ",c)
print("Total: ",s)



