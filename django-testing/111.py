dp = [int(0 < d < 9) for d in range(9)]
for _ in range(11):
    dp = [sum(dp[d] * (n > d if (d+n) % 2 == 0 else n < d) for d in range(9)) for n in range(9)]
print(sum(dp))