class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # n = len(nums)
        # for i in range(n):
        #     for j in range(i+1,n):
        #         if nums[i]+nums[j]==target:
        #             return [i, j]
        seen = {}
        for i,num in enumerate(nums):
            y = target - num
            if y in seen:
                return [seen[y], i]
            seen[num] = i
