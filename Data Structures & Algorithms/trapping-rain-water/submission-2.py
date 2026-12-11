class Solution:
    def trap(self, height: List[int]) -> int:
        """2 pointer.since we take min of both maxes,the lower max matters in calculation.Update maxl and maxr after the calculation.Total=max(0,min(maxL,maxR)-height[i])"""
        l,r=0,len(height)-1
        total=0
        maxL=height[l]
        maxR=height[r]
        while(l<r):
            if maxL<=maxR:
                total+=max(0,maxL-height[l])
                l+=1
                maxL=max(maxL,height[l])
            else:
                total+=max(0,maxR-height[r])
                r-=1
                maxR=max(maxR,height[r])
        return total

        