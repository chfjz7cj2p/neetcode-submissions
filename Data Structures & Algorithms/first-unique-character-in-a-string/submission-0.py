from collections import Counter

class Solution:
    def firstUniqChar(self, s: str) -> int:
        filtered_dict = {k: v for k, v in Counter(s).items() if v == 1}
        for i, char in enumerate(s):
            if char in filtered_dict.keys():
                return i
        return -1