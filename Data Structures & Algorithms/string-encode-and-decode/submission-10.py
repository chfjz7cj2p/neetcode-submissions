class Solution:

    def encode(self, strs: List[str]) -> str:
        result = [f"{len(string)}#{string}" for string in strs]
        return "".join(result)

    def decode(self, s: str) -> List[str]:
        result = []
        for _ in range(s.count("#")):
            tag_index = s.index("#")
            str_len = int(s[0:tag_index])
            result.append(s[tag_index+1:tag_index+1+str_len])
            s = s[tag_index+1+str_len:]
        return result
