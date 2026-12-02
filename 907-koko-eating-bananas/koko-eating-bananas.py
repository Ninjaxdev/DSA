class Solution:

    def eat(self,piles,n,k):

        time=0
        for i in range(n):
            time=time+piles[i]//k
            if piles[i]%k!=0 :
                time+=1
        
        return time

    def minEatingSpeed(self, piles: list[int], h: int) -> int:
        low=1
        high=max(piles)
        n=len(piles)
        res=-1
        while(low<=high):
            mid=(high+low)//2
            time=self.eat(piles,n,mid)
            if time>h :
                low=mid+1
            else:
                res=mid
                high=mid-1
        return res