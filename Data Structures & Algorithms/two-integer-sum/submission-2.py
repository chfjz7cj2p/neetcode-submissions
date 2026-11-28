class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        for i, v in enumerate(nums):
            diff = target - v
            if diff in nums:
                return [i, nums.index(diff)]