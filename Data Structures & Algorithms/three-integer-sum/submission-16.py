class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:

 
        nums.sort()
        res = []

        for a in range(len(nums)):

            if a > 0 and nums[a] == nums[a-1]:
                continue

            i = a+1
            j = len(nums)-1
            target = -1*nums[a]
            while i < j:
                curr_sum = nums[i]+nums[j]
                if curr_sum > target:
                    j -= 1
                elif curr_sum < target:
                    i += 1
                else:
                    sol = [nums[a],nums[i],nums[j]]
                    res.append(sol)

                    i += 1
                    j -= 1

                    while i < j and nums[i] == nums[i-1]:
                        i += 1
                    

        return res
                