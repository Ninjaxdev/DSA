import heapq

class pair:
    def __init__(self,first,second):
        self.first=first
        self.second=second
    
    def __lt__(self,other):
        if self.first!=other.first:
            return self.first>other.first
        return self.second<other.second


class Solution:
    def kClosest(self, points: list[list[int]], k: int) -> list[list[int]]:
        max_heap=[]
        for point in points:
            distance=sqrt(pow(point[0],2)+pow(point[1],2))
            curr=pair(distance,(point[0],point[1]))
            if len(max_heap)<k:
                heapq.heappush(max_heap,curr)
            elif max_heap[0].first>curr.first:
                heapq.heapreplace(max_heap,curr)
        return [curr.second for curr in max_heap]