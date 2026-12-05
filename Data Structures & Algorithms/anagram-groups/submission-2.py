class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        groups = defaultdict(list)
        for n in strs:
            sortedStr = "".join(sorted(n))
            groups[sortedStr].append(n)
        return groups.values()

        