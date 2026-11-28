from collections import Counter

class Solution:
    def findTheDifference(self, s: str, t: str) -> str:
        str_count = Counter(s)
        for tt in t:
            str_count[tt] -= 1
            if str_count[tt] < 0:
                return tt
