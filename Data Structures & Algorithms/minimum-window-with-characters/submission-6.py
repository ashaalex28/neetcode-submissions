class Solution:
    def minWindow(self, s: str, t: str) -> str:
        """create tFreqMap.Count of it is required.
        create window freqmap as r traverses.check if formed== required.only then it becomes a valid window."""
        tFreqMap={}
        for c in t:
            tFreqMap[c]=tFreqMap.get(c,0)+1
        l,r=0,0
        winMap={}
        minString=len(s)+1
        res=""
        formed=0
        required=len(tFreqMap)
        while r<len(s):
            winMap[s[r]]=winMap.get(s[r],0)+1
            if s[r] in tFreqMap and winMap[s[r]]==tFreqMap[s[r]]:
                formed+=1
            r+=1
            
            while formed==required:#valid window
                
                if r-l<minString:
                    minString=r-l
                    res=s[l:r]
                    
                #shrink window
                if s[l] in tFreqMap and winMap[s[l]]==tFreqMap[s[l]]:
                    winMap[s[l]]=winMap.get(s[l],0)-1
                    formed-=1
                elif s[l] in tFreqMap:
                    winMap[s[l]]=winMap.get(s[l],0)-1
                l+=1
        return res        
            



        