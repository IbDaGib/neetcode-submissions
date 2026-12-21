class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        l = 0
        COLS, ROWS = len(matrix[0]), len(matrix)
        r = (ROWS * COLS) - 1
        while l <= r:
            m = (l+r) // 2
            row = m // COLS 
            col = m % COLS
            if target == matrix[row][col]:
                return True
            if target < matrix[row][col]:
                r = m - 1
            else:
                l = m + 1
        return False