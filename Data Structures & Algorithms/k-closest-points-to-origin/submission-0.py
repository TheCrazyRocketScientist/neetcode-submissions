from math import sqrt

class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:

        distances = []

        for x,y in points:
            dist = sqrt((x)**2 + (y)**2)
            distances.append((-1*dist,x,y))

        heap = distances[:k]
        heapq.heapify(heap)

        for d in distances[k:]:
            heapq.heappush(heap,d)
            if len(heap) > k:
                heapq.heappop(heap)
        
        return [[x,y] for (d,x,y) in heap]