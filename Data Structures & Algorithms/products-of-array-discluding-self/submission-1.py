class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
       """prefix Array=product upto that point from left
       default is 1[1,1,2,8]
       postfixArr=product of all elements upto that point from right [48,24,6,1]
       res=[prf*post at each index]"""
       prefix,postfix=[1]*len(nums),[1]*len(nums)
       prefProduct=1
       postProduct=1
      
       for i,num in enumerate(nums):
            j=len(nums)-i-1
            prefix[i]=prefProduct
            prefProduct*=num
            postfix[j]=postProduct
            postProduct*=nums[j]
       
       
            
       
       res=[]
       for i in range(len(nums)):
            res.append(prefix[i]*postfix[i])
       return res


        
