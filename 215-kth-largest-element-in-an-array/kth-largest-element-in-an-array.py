import heapq
class Solution:
    def findKthLargest(self, nums: list[int], k: int) -> int:
        max_heap=[-x for x in nums]
        heapq.heapify(max_heap)
        i=0
        while i<k-1:
            heapq.heappop(max_heap)
            i+=1
        
        return -max_heap[0]
