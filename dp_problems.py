#!/usr/bin/env python3
"""Classic DP — knapsack, LCS, LIS, coin change, edit distance."""
import sys
def knapsack(W, weights, values):
    n=len(weights); dp=[[0]*(W+1) for _ in range(n+1)]
    for i in range(1,n+1):
        for w in range(W+1):
            dp[i][w]=dp[i-1][w]
            if weights[i-1]<=w: dp[i][w]=max(dp[i][w], dp[i-1][w-weights[i-1]]+values[i-1])
    return dp[n][W]
def lcs(a, b):
    m,n=len(a),len(b); dp=[[0]*(n+1) for _ in range(m+1)]
    for i in range(1,m+1):
        for j in range(1,n+1):
            dp[i][j]=dp[i-1][j-1]+1 if a[i-1]==b[j-1] else max(dp[i-1][j],dp[i][j-1])
    return dp[m][n]
def lis(arr):
    from bisect import bisect_left
    tails=[]
    for x in arr:
        pos=bisect_left(tails, x)
        if pos==len(tails): tails.append(x)
        else: tails[pos]=x
    return len(tails)
def coin_change(coins, amount):
    dp=[float("inf")]*(amount+1); dp[0]=0
    for c in coins:
        for a in range(c, amount+1): dp[a]=min(dp[a], dp[a-c]+1)
    return dp[amount] if dp[amount]!=float("inf") else -1
def edit_distance(a, b):
    m,n=len(a),len(b); dp=[[0]*(n+1) for _ in range(m+1)]
    for i in range(m+1): dp[i][0]=i
    for j in range(n+1): dp[0][j]=j
    for i in range(1,m+1):
        for j in range(1,n+1):
            dp[i][j]=dp[i-1][j-1] if a[i-1]==b[j-1] else 1+min(dp[i-1][j],dp[i][j-1],dp[i-1][j-1])
    return dp[m][n]
def cli():
    print(f"  Knapsack(W=10, w=[2,3,4,5], v=[3,4,5,6]): {knapsack(10,[2,3,4,5],[3,4,5,6])}")
    print(f"  LCS('ABCBDAB','BDCAB'): {lcs('ABCBDAB','BDCAB')}")
    print(f"  LIS([10,9,2,5,3,7,101,18]): {lis([10,9,2,5,3,7,101,18])}")
    print(f"  CoinChange([1,5,10,25], 67): {coin_change([1,5,10,25],67)}")
    print(f"  EditDist('kitten','sitting'): {edit_distance('kitten','sitting')}")
if __name__=="__main__": cli()
