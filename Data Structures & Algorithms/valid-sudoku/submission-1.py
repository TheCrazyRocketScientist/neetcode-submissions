class Solution:

    def boardHelper(self,arr: List[List[str]]) -> bool:
        #get number of digits in rows
        numbers = len(arr)-arr.count(".")
        #get unique numbers in rows
        numbers_set = set(arr)
        unique_nums = len(numbers_set)
        if "." in numbers_set:
            unique_nums -= 1
        if(numbers-unique_nums != 0):
            return False
        return True

    def isValidBoard(self,board: List[List[str]]) -> bool:
        for row in board:
            if(self.boardHelper(row) == False):
                return False
        for col_num in range(len(board)):
            col = [row[col_num] for row in board]
            if(self.boardHelper(col) == False):
                return False
        return True

    def isValidSudoku(self,board: List[List[str]]) -> bool:
        for i in range(0,9,3):
            for j in range(0,9,3):
                cell = [row[j:j+3] for row in board[i:i+3]]
                cell_array = [item for row in cell for item in row]
                if(self.boardHelper(cell_array) == False):
                    return False
        if(self.isValidBoard(board) == False):
            return False
        return True
                

 