class Solution:

    def encode(self, strs: List[str]) -> str:
        ans = ""
        for x in strs:
            ans = ans+str(len(x))+"#"+x
        return ans

    def decode(self, s: str) -> List[str]:
        num = ""
        res = []
        x = 0
        while x < len(s):
            print(x)
            if(s[x].isdigit()):
                num += s[x]
            elif s[x] == "#":
                res.append(s[x+1:x+1+int(num)])
                print(s[x+1:x+1+int(num)])
                x = x+int(num)
                num = ""
            x += 1
        print(res)
        return res
