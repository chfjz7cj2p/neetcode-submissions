from collections import defaultdict

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counter = defaultdict(int)
        bucket = [[] for _ in range(len(nums)+1)]
        for num in nums:
            counter[num] += 1
        for i, v in counter.items():
            bucket[v].append(i)
        return [num for i in bucket if i for num in i][-k:]