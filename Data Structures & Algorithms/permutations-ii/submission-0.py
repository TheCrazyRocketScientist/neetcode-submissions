class Solution:
    def permuteUnique(self, nums: List[int]) -> List[List[int]]:

        nums.sort()
        perms = []
        counts = Counter(nums)

        def genPerms(res):

            if len(res) >= len(nums):
                perms.append(res[:])
                return

            prev = None

            for j in range(len(nums)):
                                
                if nums[j] != prev and counts[nums[j]] > 0:
                    res.append(nums[j])
                    counts[nums[j]] -= 1

                    genPerms(res)

                    counts[nums[j]] += 1
                    res.pop()
                prev = nums[j]

            return

        genPerms([])
        return perms