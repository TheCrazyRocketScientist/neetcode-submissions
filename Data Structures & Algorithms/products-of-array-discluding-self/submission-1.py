class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        res = []
        pref = []
        suff = []
        temp = 1
        for num in nums:
            temp = num*temp
            pref.append(temp)
        temp = 1
        for num in nums[::-1]:
            temp= num*temp
            suff.append(temp)
        suff = suff[::-1]
        res.append(suff[1])
        for n in range(1,len(nums)-1):
            res.append(pref[n-1]*suff[n+1])
        res.append(pref[-2])
        return res
