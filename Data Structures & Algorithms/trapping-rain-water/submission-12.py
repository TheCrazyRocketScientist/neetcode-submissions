class Solution:
    def trap(self, height: List[int]) -> int:

        l = 0
        r = len(height)-1
        res = 0
        left = 0
        right = 0

        while l < r:

            left = max(left,height[l])
            right = max(right,height[r])

            if left < right:
                w = left - height[l]
                l += 1
            else:
                w = right - height[r]
                r -= 1

            if w > 0:
                res += w

        return res