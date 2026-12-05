class NumMatrix:

    def __init__(self, matrix: List[List[int]]):

        R = len(matrix)
        C = len(matrix[0])

        padded = [[0]*(C+1) for _ in range(R+1)]

        for i in range(len(matrix)):
            for j in range(len(matrix[0])):
                padded[i+1][j+1] = matrix[i][j] + padded[i+1][j]
        
        for j in range(len(matrix[0])):
            for i in range(len(matrix)):
                padded[i+1][j+1] += padded[i][j+1]

        self.matrix = padded
        
    def sumRegion(self, row1: int, col1: int, row2: int, col2: int) -> int:
        return self.matrix[row2+1][col2+1] - self.matrix[row2+1][col1] - self.matrix[row1][col2+1] + self.matrix[row1][col1]
        


# Your NumMatrix object will be instantiated and called as such:
# obj = NumMatrix(matrix)
# param_1 = obj.sumRegion(row1,col1,row2,col2)