class Solution:
    def bestTeamScore(self, scores: list[int], ages: list[int]) -> int:
        arr = [[scores[i], ages[i]] for i in range(len(scores))]
        arr.sort()
        dp = [arr[i][0] for i in range(len(scores))]

        for i in range(len(arr)):
            ms, ma = arr[i]
            for j in range(i):
                sc, ag = arr[j]
                if ma >= ag:
                    dp[i] = max(dp[i], ms + dp[j])
            
        return max(dp)