class Solution:
    def sumOfBeauties(self, nums: list[int]) -> int:
        n = len(nums)
        pre = [0] * n
        suf = [0] * n

        pre[0] = nums[0]
        suf[n-1] = nums[n-1]

        for i in range(1,n):
            pre[i] = max(nums[i-1], pre[i-1])
        
        for i in range(n-2, -1, -1):
            suf[i] = min(nums[i+1], suf[i+1])
        
        ans = 0

        for i in range(1, n-1):
            if pre[i] < nums[i] < suf[i]:
                ans += 2
            elif nums[i-1] < nums[i] < nums[i+1]:
                ans += 1
        
        return ans