class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        for i, v in enumerate(nums):
            diff = target - v
            if diff in nums:
                j = nums.index(diff)
                if i != j: 
                    return [i, j]
                else:
                    return [i, nums.index(diff, j + 1)]