import heapq
class pair:
    def __init__(self,first,second):
        self.first=first
        self.second=second

    def __lt__(self,other):
        if(self.first!=other.first):
            return self.first<other.first
        
        return self.second<other.second


class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        hashmap={}
        # pair={freq:num}
        min_heap=[]
        for x in nums:
            hashmap[x]=hashmap.get(x,0)+1
        
        for num,freq in hashmap.items():
            item=pair(freq,num)
            
            if len(min_heap)<k:
                heapq.heappush(min_heap,item)
            elif freq>min_heap[0].first:
                heapq.heapreplace(min_heap, item) #when we have to perform pop and push together then use heapreplace
                # heapq.heappop()
                # heapq.heappush(min_heap,item)
        return [item.second for item in min_heap]


        