class Solution:
    def trap(self, height: List[int]) -> int:

        max_h = max(height)
        res = 0
        level = [0]*len(height)

        for i in range(1,max_h+1):

            for j in range(len(height)):
                if height[j] >= i:
                    level[j] += 1
            a = 0
            b = 0
            start = 0

            #print(level)
            while start < len(level) and height[start] < i:
                start += 1
            
            a = start

            for b in range(start+1,len(level)):
                if height[b] >= i:
                    #print((a,b,b-a-1,res))
                    res += (b-a-1)
                    a = b

        return res

        