from collections import defaultdict

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        seen = defaultdict(list)
        for i, v in enumerate(strs):
            sorted_v = "".join(sorted(v))
            seen[sorted_v].append(v)
        return list(seen.values())