class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = defaultdict(int)
        ans = []
        for n in nums:
            count[n] += 1
        count = dict(count)
        for x in range(k):
            ans.append(max(count,key=count.get))
            count.pop(max(count,key=count.get))
        return ans