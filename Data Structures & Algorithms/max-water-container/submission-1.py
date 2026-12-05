class Solution:
    def maxArea(self, heights: List[int]) -> int:
        i = 0
        j = len(heights)-1
        last_area = 0
        while i < j:
            area = heights[j] if heights[i] > heights[j] else heights[i]
            area *= (j-i)
            if heights[i] > heights[j]:
                j-= 1
            else:
                i += 1
            if last_area < area:
                last_area = area
        return last_area


            
        