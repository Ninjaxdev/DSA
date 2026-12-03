class Solution:

    def forreal(self,bloomDay,n,mid,m,k):
        b=0
        c=0
        for i in range(n):
            if bloomDay[i]<=mid:
                c+=1
            else:
                c=0
            if c==k:
                b+=1
                c=0
        if b>=m:
            return True
        else:
            return False



    def minDays(self, bloomDay: list[int], m: int, k: int) -> int:
        ans=-1
        n=len(bloomDay)
        if m*k>n:
            return ans
        
        low=1
        high=max(bloomDay)
        while(low<=high):
            mid=(low+high)//2 #koi day predict krke dega ki itne time tk boquet bn jane chahiye
            bnskte=self.forreal(bloomDay,n,mid,m,k)
            
            if bnskte:
                ans=mid
                high=mid-1
            else:
                low=mid+1
        
        return ans
