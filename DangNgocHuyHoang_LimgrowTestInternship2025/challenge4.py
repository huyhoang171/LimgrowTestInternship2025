# xoa chinh xac k ky tu 
# kiem tra xem co the sap xep thanh chuoi doi xung khong

from collections import Counter

def can_form_palindrome(n, k, s):
    remain_len = n - k
    if remain_len <= 0:
        return "NO"

    freq = Counter(s)
    odd_count = sum(1 for v in freq.values() if v % 2 == 1)

    odd_min = max(0, odd_count - k)
    
    if odd_min <= 1:
        return "YES"
    else:
        return "NO"

t = int(input().strip())
for _ in range(t):
    try:
        n, k = map(int, input().split())
        s = input().strip()
        print(can_form_palindrome(n, k, s))
    except EOFError:
        break
