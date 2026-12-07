class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        """create a list of lists since 2 different nums can have same frequency
        create freqMap
        for items in freqmap,populate freqlist
        reverse traverse freqlist ,pop and add to res."""
        freqMap={}
        for num in nums:
            freqMap[num]=freqMap.get(num,0)+1

        freqList=[[] for i in range(len(nums)+1)]
        for num,freq in freqMap.items():
            freqList[freq].append(num)
        res=[]
        for i in range(len(freqList)-1,0,-1):
            
            for num in freqList[i]:

                res.append(num)
                if len(res)==k:
                    return res
            
                
        
