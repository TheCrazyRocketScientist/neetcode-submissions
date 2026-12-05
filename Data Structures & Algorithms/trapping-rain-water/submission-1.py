class Solution:
    def trap(self, height: List[int]) -> int:

        max_h = max(height)
        res = 0

        for i in range(max_h):
            level = []
            for j in range(len(height)):
                if height[j] != 0:
                    height[j] -= 1
                    level.append(1)
                else:
                    level.append(0)
            a = 0
            b = 0

            while level[a] == 0:
                a += 1

            b = a+1

            while a < b and b < len(level):
                if level[b] == 0:
                    b += 1
                else:
                    res += b-a-1
                    a = b
                    b += 1

        return res

        