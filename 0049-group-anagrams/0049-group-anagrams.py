from collections import defaultdict
class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        hm = defaultdict(list)
        res = []
        for word in strs:
            sword = "".join(sorted(word))
            hm[sword].append(word)
        for k,v in hm.items():
            res.append(v)
        return res

        