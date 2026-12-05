class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:

        i = 0
        j = 0
        
        substr = 0
        window = set()

        while j <= len(s):

            if(len(s[i:j]) != len(set(s[i:j]))):
                i += 1
            else:

                if(substr < j-i):
                    substr = j-i
                    print(f"{substr} {s[i:j]}")

                j += 1

        return substr


            
            
