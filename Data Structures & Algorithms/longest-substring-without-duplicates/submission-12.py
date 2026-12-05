class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:

        l = 0 
        r = 0
        res  = 0
        str_set = set()

        while r < len(s):

            if s[r] in str_set:
                while s[r] in str_set:
                    str_set.remove(s[l])
                    l += 1
            str_set.add(s[r])
            res = max(res,r-l+1)

            r += 1
        
        return res

                

            

            


        