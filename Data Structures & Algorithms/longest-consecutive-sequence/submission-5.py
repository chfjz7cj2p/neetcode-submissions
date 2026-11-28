class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums = sorted(set(nums))
        sequence = []
        accum = 0
        if len(nums) > 1:
            for i in range(1, len(nums)):
                if nums[i]-nums[i-1] == 1:
                    accum += 1
                    sequence.append(accum)
                else:
                    accum = 0
                    sequence.append(accum)
            return max(sequence) + 1
        if not nums:
            return 0
        return 1