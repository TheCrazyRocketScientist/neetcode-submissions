import heapq

class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:


        stones = [-1*x for x in stones]
        heapq.heapify(stones)


        while len(stones) > 1:
            x = -1*heapq.heappop(stones)
            y = -1*heapq.heappop(stones)
            if x > y:
                heapq.heappush(stones,-1*(x-y))
            else:
                heapq.heappush(stones,-1*(y-x))

        return -1*stones[0]






        