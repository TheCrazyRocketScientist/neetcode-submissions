class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:

        low = 1
        high = max(piles)

        while low <= high:

            time = 0
            mid = low + ((high-low)//2)

            for pile in piles:
                time += math.ceil(pile/mid)
            
            if(time <= h):
                res = mid
                high = mid-1

            else:
                low = mid+1

        return res
