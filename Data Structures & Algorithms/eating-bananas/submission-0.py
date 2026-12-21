class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        """k->search space is 1 to max(piles)
        calculate actual hours to eat at mid of 1to max(piles)
        if actual hours<h,update k and adjust search space from 1 to mid-1
        if actual hours>h,adjust search space from mid+1 to max(piles)"""
        start=1
        end=max(piles)
        k=max(piles)
        while start<=end:
            midK=start+((end-start)//2)
            
            #calculate actual hours
            actuals=0
            for num in piles:
                actuals+=math.ceil(num/midK)
            
            if actuals<=h:
                k=min(k,midK)
                end=midK-1
            elif actuals>h:
                start=midK+1
        return k




        