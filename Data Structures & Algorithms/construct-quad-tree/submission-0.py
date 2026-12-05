"""
# Definition for a QuadTree node.
class Node:
    def __init__(self, val, isLeaf, topLeft, topRight, bottomLeft, bottomRight):
        self.val = val
        self.isLeaf = isLeaf
        self.topLeft = topLeft
        self.topRight = topRight
        self.bottomLeft = bottomLeft
        self.bottomRight = bottomRight
"""

class Solution:
    def checkQuadrant(self,row_start,row_end,col_start,col_end,grid):
        node = Node(None,None,None,None,None,None)
        node.val = grid[row_start][col_start]
        node.isLeaf = True

        for i in range(row_start,row_end):
            for j in range(col_start,col_end):
                if grid[i][j] != grid[row_start][col_start]:
                    node.isLeaf = False
                    break
        if not node.isLeaf:
            row_mid = (row_end+row_start)//2
            col_mid = (col_end+col_start)//2

            node.topLeft = self.checkQuadrant(row_start,row_mid,col_start,col_mid,grid)
            node.topRight = self.checkQuadrant(row_start,row_mid,col_mid,col_end,grid)
            node.bottomLeft = self.checkQuadrant(row_mid,row_end,col_start,col_mid,grid)
            node.bottomRight = self.checkQuadrant(row_mid,row_end,col_mid,col_end,grid)
        
        return node



    def construct(self, grid: List[List[int]]) -> 'Node':
        return self.checkQuadrant(0,len(grid),0,len(grid[0]),grid)

