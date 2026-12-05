class Solution:
    def isAnagram(self, s: str, t: str) -> bool:  
        s = {x:s.count(x) for x in set(s)}
        t = {x:t.count(x) for x in set(t)}
        if(s == t):
            return True
        return False
        