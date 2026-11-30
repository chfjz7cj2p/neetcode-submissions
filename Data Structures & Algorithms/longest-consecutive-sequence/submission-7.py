class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        sorted_nums = sorted(set(nums))
        max_seq = 0
        current_seq = 1
        for i in range(1, len(sorted_nums)):
            if sorted_nums[i] - sorted_nums[i-1] == 1:
                current_seq += 1
                max_seq = max(current_seq, max_seq)
            else:
                current_seq = 0
        return max_seq
