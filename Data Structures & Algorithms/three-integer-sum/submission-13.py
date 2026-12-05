class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:

 
        nums.sort()
        res = []

        # a+nums[i]+nums[j] = 0
        # nums[i]+nums[j] = -a

        for a in range(len(nums)):
            print(f"fixing {nums[a]}")
            i = 0
            j = len(nums)-1
            target = -1*nums[a]
            while i < j:
                if i == a:
                    i += 1
                elif j == a:
                    j -= 1
                else:
                    curr = nums[i]+nums[j]
                    if curr > target:
                        j -= 1
                    elif curr < target:
                        i += 1
                    else:
                        t = [nums[a],nums[i],nums[j]]
                        t.sort()
                        if t not in res:
                            res.append(t)
                        i += 1
                        j -= 1
        return res
                