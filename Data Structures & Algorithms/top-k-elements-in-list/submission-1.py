class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        """create count map from nums.
        push into a min heap which bubbles up the smallest counts.pop them when heap items>k
        in the end we have 2 items in heap,pop them into res"""

        countMap={}
        for num in nums:
            countMap[num]=countMap.get(num,0)+1
        heap=[]
        for num,freq in countMap.items():
            
            heapq.heappush(heap,(freq,num)) 
            while len(heap)>k:
                heapq.heappop(heap) 
         
        res=[]
        while len(res)<k:
            res.append(heapq.heappop(heap)[1])
        return res
