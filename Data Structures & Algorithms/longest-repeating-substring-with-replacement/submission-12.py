class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        left = 0
        counts = Counter()
        replacement = 0
        common_counts = 0

        for right in range(0,len(s)):

            counts[s[right]] += 1
            common_counts = max(common_counts,counts[s[right]])

            if((right-left+1) - common_counts <= k):
                replacement = max(replacement,right-left+1)
                continue
            else:
                counts[s[left]] -= 1
                left += 1

        return replacement
"""
aaaaabbaa
i      j

"""





        
