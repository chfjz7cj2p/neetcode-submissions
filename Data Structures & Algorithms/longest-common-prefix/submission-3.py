class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        pattern = ''
        if len(strs) == 1:
            return strs[0]
        for char in strs[0]:
            if char in strs[1]:
                pattern = f'{pattern}{char}'
            else:
                break
        for word in strs:
            if pattern not in word:
                return ""
        return pattern