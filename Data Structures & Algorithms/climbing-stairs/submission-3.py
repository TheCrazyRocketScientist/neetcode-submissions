class Solution:
    def climbStairs(self, n: int) -> int:

        if n == 1:
            return 1

        step_1 = 1
        step_2 = 1

        for i in range(n-2,-1,-1):
            next_step = step_1+step_2
            step_2 = step_1
            step_1 = next_step

        return step_1
       

        