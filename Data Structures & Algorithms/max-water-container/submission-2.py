class Solution:
    def maxArea(self, heights: List[int]) -> int:
        """pointer at l and r,calculate area for each l&r,update max area
        area=(distance between indices=r-l)*min(heights at indices)"""
        l,r=0, len(heights)-1
        maxArea=0
        while l<r:
            area=(r-l)*min(heights[l],heights[r])
            maxArea=max(maxArea,area)
            if heights[l]<heights[r]:
                l+=1
            else:    
                r-=1
        return maxArea

        