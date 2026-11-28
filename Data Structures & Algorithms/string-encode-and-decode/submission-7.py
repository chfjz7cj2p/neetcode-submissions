class Solution:

    def encode(self, strs: list[str]) -> str:
        encoded = [f"{len(string)}#{string}" for string in strs]
        return "".join(encoded)

    def decode(self, s: str) -> list[str]:
        decoded = []
        i = j = 0
        while j < len(s):
            if s[j] == "#":
                wstart = j + 1
                wend = wstart + int(s[i:j])
                decoded.append(s[wstart:wend])
                i = j = wend
            else:
                j += 1
        return decoded