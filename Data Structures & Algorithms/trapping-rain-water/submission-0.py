class Solution:
    def trap(self, height: List[int]) -> int:
        """if index is 0 or -1 cant hold water?? some boundary condition
        left[0 0 2 2 3 3 3 3 3 3]
        right[3 3 3 3 3 3 3 2 1 0]
        water[0 0 2 0 2 3 2 0 0 0]"""
        maxleftarray=[0]*len(height)
        max_left=0
        for i, h in enumerate(height):
            maxleftarray[i] = max_left
            max_left = max(max_left, h)
        maxrightArray=[0]*len(height)
        max_right=0
        for i in range(len(height)-1,0,-1):
            maxrightArray[i]=max_right
            max_right=max(max_right,height[i])
        water=[0]*len(height)
        for i in range(len(height)):
            water[i]=max(0,min(maxleftarray[i],maxrightArray[i])-height[i])
        sum=0
        for i in range(len(height)):
            sum+=water[i]
        return sum
