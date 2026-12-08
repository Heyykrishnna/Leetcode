class Solution:
    def sortColors(self, nums: list[int]) -> None:
        i = 0
        j = 0
        r = len(nums) - 1

        while r >= j:
            if nums[j] == 0:
                nums[i], nums[j] = nums[j], nums[i]
                j += 1
                i += 1
            elif nums[j] == 2:
                nums[j], nums[r] = nums[r], nums[j]
                r -= 1
            else:
                j += 1