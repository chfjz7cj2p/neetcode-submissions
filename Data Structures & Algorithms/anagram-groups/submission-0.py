class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        seen = {}
        for i, v in enumerate(strs):
            sorted_v = "".join(sorted(v))
            if sorted_v in seen:
                seen[sorted_v].append(v)
            else:
                seen[sorted_v] = [v]
        return [seen[v] for _, v in enumerate(seen)]
