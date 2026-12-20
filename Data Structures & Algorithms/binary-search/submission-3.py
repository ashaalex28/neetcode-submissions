class Solution:
    def search(self, nums: List[int], target: int) -> int:
        """find mid.if target> nums[mid],search mid+1 to end else,start to mid-1
        """
        start=0
        end=len(nums)-1
        
        while start<=end:
            if start==end:
                mid=start
            else:
                mid=1+(start+end)//2
            if target>nums[mid]:
                start=mid+1
            elif target<nums[mid]:
                end=mid-1
            else:
                return mid
        return -1
        