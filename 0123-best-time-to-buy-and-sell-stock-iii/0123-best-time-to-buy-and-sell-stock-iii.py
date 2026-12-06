class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        n = len(prices)
        dp = [[0] * 5 for i in range(n + 1)]

        for i in range(n - 1, -1, -1):
            for j in range(4):
                if j % 2 == 0:
                    dp[i][j] = max(dp[i + 1][j], -prices[i] + dp[i + 1][j + 1])
                else:
                    dp[i][j] = max(dp[i + 1][j], prices[i] + dp[i + 1][j + 1])
        
        return dp[0][0]