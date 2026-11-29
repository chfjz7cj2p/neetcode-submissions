class Solution:

    def encode(self, strs: List[str]) -> str:
        result = [f"{len(string)}#{string}" for string in strs]
        return "".join(result)

    def decode(self, s: str) -> List[str]:
        result = []
        start = 0
        while start < len(s):
            tag_index = s.index("#", start)
            str_len = int(s[start:tag_index])
            result.append(s[tag_index+1:tag_index+1+str_len])
            start = tag_index+1+str_len
        return result
