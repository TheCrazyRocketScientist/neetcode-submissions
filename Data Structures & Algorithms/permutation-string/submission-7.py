class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
    
        i = 0
        str_counts = Counter(s1)
        counts = defaultdict(int)
        
        for j in range(len(s2)):

            if s2[j] not in s1:
                i = j
            else:
                while s2[j] in s1 and counts[s2[j]] < str_counts[s2[j]]:

                    counts[s2[j]] += 1

                    if counts == str_counts:
                        return True

                    if j != len(s2)-1:
                        j += 1
                    else:
                        return False

                for k in counts:
                    counts[k] = 0
                
                i = j

        return False