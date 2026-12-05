class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        perms = []
        
        def generatePermutations(res,res_set):
            if len(res) == len(nums):
                perms.append(res[:])
                return
            for j in range(len(nums)):
                if nums[j] not in res_set:
                    res.append(nums[j])
                    res_set.add(nums[j])
                    generatePermutations(res,res_set)
                    res_set.remove(nums[j])
                    res.pop()
            return
        generatePermutations([],set())
        return perms

