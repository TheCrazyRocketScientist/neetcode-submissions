class Solution:
    def shipWithinDays(self, weights: List[int], days: int) -> int:
        i = max(weights)
        j = sum(weights)

        while i <= j:

            mid = (i+j)//2
            wt = 0
            d = 0
            for w in weights:
                wt += w
                if wt > mid:
                    wt = w
                    d += 1   
            if days > d:
                res = mid
                j = mid-1
            else:
                i = mid+1

        return res             


        