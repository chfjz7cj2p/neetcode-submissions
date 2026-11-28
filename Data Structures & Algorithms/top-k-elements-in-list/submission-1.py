from collections import defaultdict

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counter = defaultdict(int)
        for num in nums:
            counter[num] += 1
        counter = dict(sorted(counter.items(), key=lambda item: item[1], reverse=True))
        return list(counter.keys())[0:k]