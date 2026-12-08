class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        """convert list to set to check consecutive number appears in set
        for each num keep a counter that increments when you find a +1 in the set
        overwrite it with  a bigger counter if found later"""
        s=set(nums)
        maxlength=0
        for num in nums:
            length=1
            while num-1 not in s and num+length in s:
                length+=1
            maxlength=max(maxlength,length)
        return maxlength