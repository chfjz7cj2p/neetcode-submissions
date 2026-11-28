class Solution:

    def encode(self, strs: list[str]) -> str:
        encoded = [f"{len(string)}#{string}" for string in strs]
        return "".join(encoded)

    def decode(self, s: str) -> list[str]:
        decoded = []
        i = 0
        j = 0
        while j < len(s):
            if s[j] == "#":
                wstart = j + 1
                wend = wstart + int(s[i:j])
                decoded.append(s[wstart:wend])
                j = wend
                i = wend
            j += 1
        return decoded