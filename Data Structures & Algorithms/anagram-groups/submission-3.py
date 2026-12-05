class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        groups = defaultdict(list)
        for n in strs:
            strCount = [0]*26
            for chars in n:
                strCount[ord(chars)-ord('a')] += 1
            groups[tuple(strCount)].append(n)
        return groups.values()

        