class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        res = [1]*len(nums)
        pref = [1]*len(nums)
        suff = [1]*len(nums)
        for i in range(len(nums)):
            suff[i] = nums[::-1][i]*suff[i-1]
        suff.reverse()
        for i in range(len(nums)):
            pref[i] = nums[i]*pref[i-1]
        for i in range(1,len(nums)-1):
            res[i]=pref[i-1]*suff[i+1]
        res[0] = suff[1]
        res[-1] = pref[-2]
        return res

