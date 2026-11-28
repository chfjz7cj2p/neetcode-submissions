class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        prefix = []
        for el in zip(*strs):
            if len(set(el)) == 1:
                prefix.append(el[0])
            else:
                break
        return "".join(prefix)
        