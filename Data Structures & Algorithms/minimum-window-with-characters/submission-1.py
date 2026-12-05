class Solution:
    def minWindow(self, s: str, t: str) -> str:

        t_chars = Counter(t)
        s_chars = defaultdict(int)

        i = 0
        formed = 0

        start = 0
        end = 0

        res = len(s)+1


        if len(t) > len(s):
            return ""

        for j in range(len(s)):

            if s[j] in t_chars:
                s_chars[s[j]] += 1

                if s_chars[s[j]] == t_chars[s[j]]:
                    formed += 1
            
            while i <= j and formed == len(t_chars):

                if res >= (j-i+1):

                    start = i
                    end = j
                
                    res = end-start+1

                if s[i] in t_chars:

                    if s_chars[s[i]] > t_chars[s[i]]:
                        s_chars[s[i]] -= 1

                    elif s_chars[s[i]] == t_chars[s[i]]:
                        s_chars[s[i]] -= 1
                        formed -= 1
                i += 1
        
        return s[start:end+1] if res <= len(s) else ""
