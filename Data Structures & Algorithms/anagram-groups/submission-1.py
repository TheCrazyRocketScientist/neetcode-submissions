class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        groups = {}
        for n in strs:
            temp = tuple(sorted(n))
            if temp not in groups:
                groups[temp] = [n]
            else:
                groups[temp].append(n)
        return[x for x in groups.values()]

        