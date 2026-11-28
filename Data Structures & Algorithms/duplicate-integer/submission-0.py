class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool | None:
        if len(set(nums)) == len(nums):
                return False
        return True
