class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        seen = {}
        for i in range(0, len(strs)):
            word = strs[i]
            chars = sorted(word)
            key = "".join(chars)
            if key in seen:
                seen[key].append(word)
            else:
                seen[key] = [word]
        return list(seen.values())