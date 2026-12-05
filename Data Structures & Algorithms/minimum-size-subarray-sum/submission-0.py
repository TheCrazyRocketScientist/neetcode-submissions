class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        i = 0
        j = 0
        curr_sum = 0
        min_len = len(nums)+1

        while i <= j and j < len(nums):
            curr_sum += nums[j]                                                                

            while curr_sum >= target:
                curr_sum -= nums[i]
                min_len = min((j-i+1),(min_len))
                i += 1
            j += 1

        if min_len != len(nums)+1:
            return min_len
        return 0