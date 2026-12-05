
class Solution:

    def checkInclusion(self, s1: str, s2: str) -> bool:

        i = 0

        s1_counts = Counter(s1)
        s2_counts = defaultdict(int)
  
        for j in range(len(s2)):

            s2_counts[s2[j]] += 1

            if j >= len(s1):
                s2_counts[s2[i]] -= 1

                if s2_counts[s2[i]] == 0:
                    del s2_counts[s2[i]]

                i = j-len(s1)+1

            if s2_counts == s1_counts:
                return True
        return False
