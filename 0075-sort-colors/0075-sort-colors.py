class Solution:
    def sortColors(self, nums: list[int]) -> None:
        i, j, r = 0, 0, len(nums) - 1

        while j <= r:
            if nums[j] == 0:
                nums[i], nums[j] = nums[j], nums[i]
                i += 1
                j += 1
            elif nums[j] == 2:
                nums[r], nums[j] = nums[j], nums[r]
                r -= 1
            else:
                j += 1





        # i, j, r = 0, 0, len(nums) - 1

        # while j <= r:
        #     if nums[j] == 0:
        #         nums[i], nums[j] = nums[j], nums[i]
        #         i += 1
        #         j += 1
        #     elif nums[j] == 2:
        #         nums[r],nums[j] = nums[j], nums[r]
        #         r -= 1
        #     else:x
        #         j += 1