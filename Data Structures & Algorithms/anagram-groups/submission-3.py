from collections import defaultdict

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        seen = defaultdict(list)
        for st in strs:
            sorted_v = "".join(sorted(st))
            seen[sorted_v].append(st)
        return list(seen.values())