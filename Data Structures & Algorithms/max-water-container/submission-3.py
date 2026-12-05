class Solution:
    def maxArea(self, heights: List[int]) -> int:

        i = 0
        j = len(heights)-1
        res = 0

        while i < j:

            width = j-i
            height = min(heights[i],heights[j])
            res = max(res,width*height)
            print(res)

            if heights[i] > heights[j]:
                j -= 1
            else:
                i += 1
        return res
        


        