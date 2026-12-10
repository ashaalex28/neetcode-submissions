class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        """sort nums array[-4 -1 -1 0 1 2]
        for each num point l and r,and check target=-current num
        to check duplicates,add the triplets to a set and convert to alist at last?"""
        nums.sort()
        res=[]
        for t in range(len(nums)):
            if nums[t]>0:
                break
            if t>0 and nums[t]==nums[t-1]:
                continue
            l=t+1
            r=len(nums)-1
            
            
            
            while l<r:
                if nums[l] +nums[r]+nums[t]==0:
                    triplet=[nums[t],nums[l],nums[r]]                    
                    res.append(triplet)
                    while l<r and nums[l]==nums[l+1]:
                        l+=1
                    l+=1
                    r-=1
                elif nums[l]+nums[r]+nums[t]<0:
                    l+=1
                elif nums[l]+nums[r]+nums[t]>0:
                    r-=1
        return res    
