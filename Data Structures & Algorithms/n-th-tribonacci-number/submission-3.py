class Solution:
    def tribonacci(self, n: int) -> int:

        if n == 0:
            return 0
        elif n <= 2:
            return 1

        next_num = 0

        i = 0
        j = 1
        k = 1

        for _ in range(3,n+1):
            next_num = i+j+k
            i = j
            j = k
            k = next_num
        
        return next_num