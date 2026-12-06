l = int(input())
n = int(input())
w = list(map(int, input().split()))
s = 0
for i in range(n):
    s += w[i]
    if s > l:
        break
if s <= l:
    print("ALL IN", sum(w))
else:
    print(i, s - w[i], "WAITING", n - i, end=" ")