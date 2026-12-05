class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:

        rows = len(matrix)
        cols = len(matrix[0])

        low = 0
        high = (rows*cols)-1

        while low <= high:

            mid = low + (high-low)//2

            print(f"{low} {mid} {high}")
            mid_element = matrix[int(mid/cols)][mid%cols]

            if(mid_element == target):
                return True
            elif(mid_element > target):
                high = mid-1
            elif(mid_element < target):
                low = mid+1
        
        return False