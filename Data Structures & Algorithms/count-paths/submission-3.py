class Solution:
    # def uniquePaths(self, m: int, n: int) -> int:
    #     dp = [[0]*(n+1) for _ in range(m+1)]
    #     dp[m-1][n-1] = 1

    #     for i in range(m-1,-1,-1):
    #         for j in range(n-1,-1,-1):
    #             dp[i][j] += dp[i][j+1] + dp[i+1][j]

    #     return dp[0][0]

    def uniquePaths(self, m: int, n: int) -> int:
        prev_row = [0]*(n+1)

        for i in range(m-1,-1,-1):
            curr_row =  [0]*(n+1)
            for j in range(n-1,-1,-1):
                if i == m-1 and j == n-1:
                    curr_row[j] = 1
                else:
                    curr_row[j] += prev_row[j]+curr_row[j+1]
            prev_row = curr_row
            
        return prev_row[0]