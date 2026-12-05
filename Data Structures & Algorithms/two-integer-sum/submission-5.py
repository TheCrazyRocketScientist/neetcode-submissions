class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        for x in range(0,len(nums)):
            try:
                print(nums[x+1:])
                return [x, nums[x+1:].index(target-nums[x])+x+1]
            except ValueError:
                pass
        