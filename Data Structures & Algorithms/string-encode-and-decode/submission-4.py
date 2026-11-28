class Solution:

    def encode(self, strs: list[str]) -> str:
        encoded = [f"{len(string)}#{string}" for string in strs]
        return "".join(encoded)

    def decode(self, s: str) -> list[str]:
        decoded = []
        i = 1
        while i < len(s):
            if s[i] == "#":
                wstart = i + 1
                wend = wstart + int(s[i-1])
                decoded.append(s[wstart:wend])
                i = wend + 1
        return decoded