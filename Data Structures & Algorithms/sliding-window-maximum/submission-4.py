class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        """take window from l,r=l+k-1
        record max and add to res .No condition to shrink window.only shrink by 1 and reclaculate max and add to list"""
        l,r=0,0
        maxHeap=[]
        res=[]

        while r<len(nums):
            while r<len(nums) and r<l+k:
                heapq.heappush(maxHeap,(-nums[r],r))
                r+=1
            res.append(-(maxHeap[0][0]))
            
            #shrink
            l+=1
            maxIndex=maxHeap[0][1]
            while l<len(nums) and len(maxHeap)>0 and maxIndex<l:
                heapq.heappop(maxHeap)
                if(len(maxHeap)>0):
                    maxIndex=maxHeap[0][1]
        return res

        