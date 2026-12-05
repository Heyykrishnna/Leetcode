class Solution:
    def longestPalindromeSubseq(self, s: str) -> int:
        n = len(s)
        arr = [[0] * n for _ in range(n)]
        for i in range(n-1, -1, -1):
            arr[i][i] = 1
            for j in range(i+1, n):
                if s[i] == s[j]:
                    arr[i][j] = arr[i+1][j-1] + 2
                else:
                    arr[i][j] = max(arr[i+1][j], arr[i][j-1])
                
        return arr[0][n-1]