import heapq

class pair:
    def __init__(self,first,second):
        self.first=first
        self.second=second
    
    def __lt__(self,other):
        if self.first!=other.first:
            return self.first<other.first
        return self.second>other.second # The word that comes later in the alphabet is worse

class Solution:
    def topKFrequent(self, words: list[str], k: int) -> list[str]:
        hashmap={}
        min_heap=[]
        for w in words:
            hashmap[w]=hashmap.get(w,0)+1
        
        for value,freq in hashmap.items():
            curr=pair(freq,value)
            if len(min_heap)<k:
                heapq.heappush(min_heap,curr)
            elif curr>min_heap[0]: # it compare first and second both from lt
                heapq.heapreplace(min_heap,curr)
            
        res = [heapq.heappop(min_heap).second for _ in range(len(min_heap))]
        return res[::-1]
        res = []
        # while min_heap:
            # worst_pair = heapq.heappop(min_heap)
            # res.append(worst_pair.second)
        # 
        # return res[::-1]
            