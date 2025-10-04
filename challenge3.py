#so cach buoc len bac thang voi moi buoc toi da K bac

MOD = 10**9 + 7

def count_ways(N, K):
    dp = [0] * (N + 1)
    dp[0] = 1
    pref = [0] * (N + 1) 
    pref[0] = 1
    for i in range(1, N + 1):
        left = i - K
        if left - 1 >= 0:
            dp[i] = (pref[i-1] - pref[left-1]) % MOD
        else:
            dp[i] = pref[i-1] % MOD
        pref[i] = (pref[i-1] + dp[i]) % MOD
    return dp[N] % MOD

N,K = map(int, input().split())
print(count_ways(N, K))
    