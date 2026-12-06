n = int(input())
c = []
vh = []
vm = []
tf = 0

for i in range(n):
  f = 0
  ln = input().split()
  p = ln[0]
  v = ln[1]
  tm = ln[2]

  if tm[0] == "0":
    h = int(tm[1:2])
  else:
    h = int(tm[0:2])

  if tm[3] == "0":
    m = int(tm[4])
  else:
    m = int(tm[3:])

  if p == "IN" and v not in c:
    c.append(v)
    vh.append(h)
    vm.append(m)
  elif p == "IN" and v in c:
    print(v, "ALREADY INSIDE")

  if p == "OUT" and v not in c:
    print(v, "NOT FOUND")
  elif p == "OUT" and v in c:
    id = c.index(v)
    eh = vh[id]
    em = vm[id]

    dh = h - eh
    tm2 = dh * 60 + abs(m - em)

    if tm2 <= 60:
      f = 20
    elif tm2 > 60:
      f = 20 + dh * 10

    print(v, "paid", f, "for", tm2, "mins")

    c.remove(v)
    vh.remove(eh)
    vm.remove(em)

  tf = tf + f

print("Still inside=", len(c))
print("Collected=", tf)