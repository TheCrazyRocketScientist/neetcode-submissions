class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        hashmap = dict(zip(nums,range(len(nums))))
        starts = {}
        max_len = 0
        temp = 0
        #first find all possible numbers which could act as start of seq
        #check if this number has num-1 not in hashmap
        #check if this number has num+1 in hashmap
        for num in hashmap:
            if(num-1 not in hashmap):
                starts[num]=hashmap[num]
        for start in starts:
            temp = start
            subseq_len = 0
            while temp in hashmap:
                temp += 1
                subseq_len += 1
            if subseq_len > max_len:
                max_len= subseq_len
        return max_len
