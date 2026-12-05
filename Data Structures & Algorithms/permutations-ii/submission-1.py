class Solution:
    def permuteUnique(self, nums: List[int]) -> List[List[int]]:

        perms = []
        counts = Counter(nums)

        def genPerms(res):

            if len(res) >= len(nums):
                perms.append(res[:])
                return

            for j in counts.keys():
                                
                if counts[j] > 0:
                    res.append(j)
                    counts[j] -= 1

                    genPerms(res)

                    counts[j] += 1
                    res.pop()

            return

        genPerms([])
        return perms