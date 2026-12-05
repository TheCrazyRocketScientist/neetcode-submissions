class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        l = 0
        maxf = 0
        res = 0

        frequency = defaultdict(int)

        for r in range(0,len(s)):
            frequency[s[r]] += 1
            maxf = max(frequency.values())
            if((r-l+1)-maxf <= k):
                res = max(res,(r-l+1))
            else:
                frequency[s[l]] -= 1
                l += 1
        return res

