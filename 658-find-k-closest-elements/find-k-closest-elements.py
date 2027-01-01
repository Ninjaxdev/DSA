import heapq

class pair:
    def __init__(self,first,second):
        self.first=first
        self.second=second
    def __lt__(self,other):
        if self.first!=other.first:
            return self.first>other.first
        return self.second>other.second

class Solution:
    def findClosestElements(self, arr: List[int], k: int, x: int) -> List[int]:
        max_heap=[]
        for i in arr:
            distance=abs(i-x)
            curr=pair(distance,i)
            if len(max_heap)<k:
                heapq.heappush(max_heap,curr)
            elif curr>max_heap[0]: #if curr is better than the worst item in the heap
                heapq.heapreplace(max_heap,curr)
        
        return sorted(item.second for item in max_heap)
        
        
        