class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:

        n = len(s)
        memo = {}

        def genCombs(r):
            if r == 0:
                return True
            
            if r in memo:
                return memo[r]

            for w in wordDict:
                l = r-len(w)
                if s[l:r] == w and l >= 0:
                    if genCombs(l):
                        memo[r] = True
                        return True

            memo[r] = False
            return False
        
        return genCombs(len(s))
        