#in ra so luong xau hoan hao

from collections import Counter

n = int(input())
s = input().strip()

freq = Counter(s)

res = 0
for count in freq.values():
    res += count * (count - 1) // 2

print(res)
