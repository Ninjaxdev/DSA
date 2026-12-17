class Solution:

    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        m=len(matrix)
        n=len(matrix[0])
        
        low=0
        high=n-1
        while low<m and high>=0:
            current=matrix[low][high]
            if(current==target):
                return True
            elif(current>target):
                high-=1
            else:
                low+=1
        return False

            
            