import heapq

class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:


        stones = [-1*x for x in stones]
        heapq.heapify(stones)


        while len(stones) > 1:
            x = -1*heapq.heappop(stones)
            y = -1*heapq.heappop(stones)
            heapq.heappush(stones,-1*(x-y))

        return -1*stones[0] if stones else 0






        