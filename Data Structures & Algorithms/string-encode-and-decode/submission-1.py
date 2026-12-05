class Solution:

    def encode(self, strs: List[str]) -> str:
        ans = ""
        for x in strs:
            ans = ans+x+"|"
        return ans
    def decode(self, s: str) -> List[str]:
        return (s.split("|")[:-1])