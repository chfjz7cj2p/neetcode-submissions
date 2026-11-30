from heapq import nlargest
from collections import Counter


class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counter = Counter(nums)
        largest = nlargest(k, counter.values())
        return [k for k, v in counter.items() if v in largest]
