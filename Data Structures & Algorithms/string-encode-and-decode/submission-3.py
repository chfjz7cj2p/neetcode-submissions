
class Solution:

    def encode(self, strs: list[str]) -> str:
        encoded = [f"{len(string)}#{string}" for string in strs]
        return "".join(encoded)

    def decode(self, s: str) -> list[str]:
        decoded = []
        for i, v in enumerate(s):
            if v == "#":
                wlen = int(s[i-1]) + 1
                decoded.append(s[i+1:i+wlen])
        return decoded