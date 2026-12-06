class Solution:
    def maxProfit(self, k: int, prices: list[int]) -> int:
        n = len(prices)
        dp = [[0] * (2 * k + 1) for i in range(n + 1)]

        for i in range(n - 1, -1, -1):
            for j in range(2 * k):
                if j % 2 == 0:
                    dp[i][j] = max(dp[i + 1][j], -prices[i] + dp[i + 1][j + 1])
                else:
                    dp[i][j] = max(dp[i + 1][j], prices[i] + dp[i + 1][j + 1])
        
        return dp[0][0]