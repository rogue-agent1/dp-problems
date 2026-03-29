#!/usr/bin/env python3
"""DP Problems - Classic dynamic programming solutions with explanations."""
import sys

def longest_common_subseq(a, b):
    m, n = len(a), len(b)
    dp = [[0]*(n+1) for _ in range(m+1)]
    for i in range(1, m+1):
        for j in range(1, n+1):
            dp[i][j] = dp[i-1][j-1] + 1 if a[i-1] == b[j-1] else max(dp[i-1][j], dp[i][j-1])
    lcs = []; i, j = m, n
    while i > 0 and j > 0:
        if a[i-1] == b[j-1]: lcs.append(a[i-1]); i -= 1; j -= 1
        elif dp[i-1][j] > dp[i][j-1]: i -= 1
        else: j -= 1
    return "".join(reversed(lcs))

def edit_distance(a, b):
    m, n = len(a), len(b)
    dp = [[0]*(n+1) for _ in range(m+1)]
    for i in range(m+1): dp[i][0] = i
    for j in range(n+1): dp[0][j] = j
    for i in range(1, m+1):
        for j in range(1, n+1):
            dp[i][j] = dp[i-1][j-1] if a[i-1] == b[j-1] else 1 + min(dp[i-1][j], dp[i][j-1], dp[i-1][j-1])
    return dp[m][n]

def longest_increasing_subseq(arr):
    n = len(arr); dp = [1] * n; parent = [-1] * n
    for i in range(1, n):
        for j in range(i):
            if arr[j] < arr[i] and dp[j] + 1 > dp[i]:
                dp[i] = dp[j] + 1; parent[i] = j
    idx = max(range(n), key=lambda i: dp[i])
    lis = []
    while idx != -1: lis.append(arr[idx]); idx = parent[idx]
    return list(reversed(lis))

def coin_change(coins, amount):
    dp = [float('inf')] * (amount + 1); dp[0] = 0; used = [[] for _ in range(amount+1)]
    for i in range(1, amount+1):
        for c in coins:
            if c <= i and dp[i-c] + 1 < dp[i]:
                dp[i] = dp[i-c] + 1; used[i] = used[i-c] + [c]
    return dp[amount] if dp[amount] != float('inf') else -1, used[amount]

def main():
    print("=== Dynamic Programming Problems ===\n")
    a, b = "ABCBDAB", "BDCAB"
    print(f"LCS('{a}', '{b}'): '{longest_common_subseq(a, b)}'")
    a, b = "kitten", "sitting"
    print(f"Edit distance('{a}', '{b}'): {edit_distance(a, b)}")
    arr = [10, 9, 2, 5, 3, 7, 101, 18]
    print(f"LIS({arr}): {longest_increasing_subseq(arr)}")
    coins, amount = [1, 5, 10, 25], 63
    count, used = coin_change(coins, amount)
    print(f"Coin change({amount}, {coins}): {count} coins = {used}")

if __name__ == "__main__":
    main()
