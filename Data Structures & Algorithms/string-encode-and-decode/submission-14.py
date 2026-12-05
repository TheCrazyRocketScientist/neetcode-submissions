class Solution:

    def encode(self, strs: List[str]) -> str:
        ans = ""
        for x in strs:
            ans = ans+str(len(x))+"#"+x
        return ans

    def decode(self, s: str) -> List[str]:
        num = ""
        res = []
        j = 0
        i = 0
        while j < len(s):
            if(s[j].isdigit()):
                num += s[j]
                j += 1
            elif s[j] == "#":
                i = j+1
                j = j+int(num)+1
                num = ""
                res.append(s[i:j])
        return res
