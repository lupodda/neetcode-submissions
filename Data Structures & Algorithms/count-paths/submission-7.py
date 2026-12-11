class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        prev_row = [0]*(n+1)
        dp = [0]*(n+1)
        dp[n-1] = 1

        for _ in range(m-1, -1, -1):
            for j in range(n-1,-1,-1):
                dp[j] += prev_row[j] + dp[j+1]
            
            prev_row = dp
            dp = [0]*(n+1)

        return prev_row[0]