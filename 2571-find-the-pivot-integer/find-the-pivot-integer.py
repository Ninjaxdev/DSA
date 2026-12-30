class Solution:
    def pivotInteger(self, n: int) -> int:
        fsum=0
        tsum=n*(n+1)//2
        for i in range(n+1):
            fsum+=i
            bsum=tsum-fsum+i
            if fsum==bsum:
                return i
        return -1
        
        



