class Solution:
    def wordPattern(self, pattern: str, s: str) -> bool:
        def encoder(input: str | list) -> list:
            seen = {}
            result = []
            index = 1
            for e in input:
                if e in seen:
                    result.append(seen[e])
                else:
                    seen[e] = index
                    result.append(index)
                    index += 1
            return result
        return encoder(pattern) == encoder(s.split())

            