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

        print(left)
        print(right)
        print(height)    

        for i in range(len(height)):
            h = min(left[i],right[i])
            ar = h - height[i]
            if  ar > 0: 
                res += ar

        return res