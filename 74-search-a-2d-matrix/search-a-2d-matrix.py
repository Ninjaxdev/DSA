class Solution:
    def searchi(self, matrix: list[list[int]], x: int) -> int:
        rows = len(matrix)
        cols = len(matrix[0])
        
        top = 0
        bottom = rows - 1
        row_idx = -1
        
        while top <= bottom:
            mid = top + (bottom - top) // 2
            if matrix[mid][cols - 1] < x:
                top = mid + 1
            else:
                row_idx = mid      # Potential row found; check if an earlier row also works
                bottom = mid - 1
                
        return row_idx # Target is larger than the largest element in the matrix

    def searchMatrix(self, matrix: list[list[int]], target: int) -> bool:
        if not matrix or not matrix[0]:
            return False
            
        cols = len(matrix[0])
        i = self.searchi(matrix, target)
        
        # Target is out of bounds for all rows
        if i == -1:
            return False
            
        low = 0
        high = cols - 1
        
        while low <= high:
            mid = low + (high - low) // 2
            if matrix[i][mid] == target:
                return True
            elif matrix[i][mid] < target:
                low = mid + 1
            else:
                high = mid - 1
                
        return False
