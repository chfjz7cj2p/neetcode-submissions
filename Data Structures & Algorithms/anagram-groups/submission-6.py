from collections import defaultdict

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        seen = defaultdict(list)
        for string in strs:        
            seen[''.join(sorted(string))].append(string)
        return [v for k, v in seen.items()]

        