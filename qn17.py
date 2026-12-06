n = int(input())
s = 0
nm = []
tt = []
rs = []

for i in range(n):
  t = 0
  g = 0
  fl = 0
  s = 0
  ln = input().split()
  nm.append(ln[0])

  for j in range(1, len(ln)):
    m = int(ln[j])
    if m < 30:
      t = t + 1
      fl = 1
    elif m >= 30 and m < 35:
      t = t + 1
      if t == 1:
        m = 35
        g = 1
    s = s + m

  if g == 1:
    rs.append("Grace")
  elif fl == 1:
    rs.append("Fail")
  else:
    rs.append("Pass")

  tt.append(s)

  if g == 1:
    print(ln[0], ":", "Total:", s, "Pass", "Grace")
  elif fl == 1:
    print(ln[0], ":", "Total:", s, "Fail")
  else:
    print(ln[0], ":", "Total:", s, "Pass")

mx = 0
idx = -1
for st in range(0, len(tt)):
  if rs[st] == "Pass" and tt[st] > mx:
    mx = tt[st]
    idx = st

if idx != -1:
  print("Topper:", nm[idx])
else:
  print("No topper")