from collections import Counter

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        num_count = Counter(nums)
        max_list = sorted(num_count.values(), reverse=True)[0:k]
        return [key for key, val in num_count.items() if val in max_list]
