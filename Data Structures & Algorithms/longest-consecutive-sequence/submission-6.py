class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        hashset = set(nums)
        max_len = 0
        for num in hashset:
            if num-1 not in hashset:
                curr = num
                while curr in hashset:
                    curr = curr+1
                curr_len = curr-num
                if(curr_len > max_len):
                    max_len = curr_len
        return max_len
