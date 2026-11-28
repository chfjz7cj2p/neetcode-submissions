class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        pattern = ''
        zipped = zip(*strs)
        for el in zipped:
            if len(set(el)) == 1:
                pattern = f'{pattern}{el[0]}'
            else:
                break
        return pattern
        