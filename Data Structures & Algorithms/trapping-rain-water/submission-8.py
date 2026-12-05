class Solution:
    def trap(self, height: List[int]) -> int:

        left = [0]*len(height)
        right = [0]*len(height)
        res = 0


        max_h = 0

        for i in range(len(height)):
            left[i] = max_h
            max_h = max(max_h,height[i])
        
        max_h = 0

        for i in range(len(height)-1,-1,-1):
            right[i] = max_h
            max_h = max(max_h,height[i])

        for i in range(1,len(height)-1):
            h = min(right[i],left[i])
            w = h-height[i]
            if w > 0:
                res += w
        
        return res
            