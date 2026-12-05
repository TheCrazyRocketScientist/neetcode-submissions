class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        hashmap = dict(zip(numbers,range(1,len(numbers)+1)))
        print(hashmap)
        for num in hashmap:
            if target-num in hashmap:
                return [hashmap[num],hashmap[target-num]]
                break

        