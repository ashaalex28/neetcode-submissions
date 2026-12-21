class Solution:
    def search(self, nums: List[int], target: int) -> int:
        """find pivot element."""

        l,r=0,len(nums)-1
        while(l<r):
            mid=l+(r-l)//2
            if nums[mid]>nums[r]:
                l=mid+1
            elif nums[mid]<nums[r]:
                r=mid
        #nums[l] will be the pibot element.binarySearch(0,l-1)
        first=self.binarySearch(nums[0:l],target)
        if(first==-1):
            res=self.binarySearch(nums[l:len(nums)],target) 
            return l+res if res>-1 else -1
        else:
            return first
        
    def binarySearch(self,partition,target):
        s=0
        e=len(partition)-1
        while(s<=e):
            mid=s+(e-s)//2
            if partition[mid]==target:
                return mid
            elif partition[mid]>target:
                e=mid-1
            else:
                s=mid+1
        return -1
       
        