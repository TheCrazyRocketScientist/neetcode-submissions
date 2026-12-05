class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        i = 1
        j = max(piles)
        while i <= j:
            mid = ((j-i)//2)+i
            time = 0
            for pile in piles:
                time += math.ceil(pile/mid)
            if time <= h:
                res = mid
                j = mid-1
            else:
                i = mid+1

      
        return res




        