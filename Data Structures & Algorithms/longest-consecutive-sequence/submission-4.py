class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        hashset = set(nums)
        starts = set()
        max_len = 0
        temp = 0
        #first find all possible numbers which could act as start of seq
        #check if this number has num-1 not in hashmap
        for num in hashset:
            if(num-1 not in hashset):
                starts.add(num)
        for start in starts:
            temp = start
            subseq_len = 0
            while temp in hashset:
                temp += 1
                subseq_len += 1
            if subseq_len > max_len:
                max_len= subseq_len
        return max_len
