class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        hashset = set(nums)
        starts = set()
        max_len = 0
        temp = 0
        #first find all possible numbers which could act as start of seq
        #check if this number has num-1 not in hashmap
        for num in hashset:
            if num-1 not in hashset:
                temp = num
                while temp in hashset:
                    temp = temp+1
                temp = temp-num
                if(temp > max_len):
                    max_len = temp
        print(max_len)
        return max_len
