class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        """create count map of sub string.Initialize window on s2
        s[r]->add to freqMap for as long as s1.If both hashmaps are not same,slide l by 1, remove it from freqMap"""
        l,r=0,0
        s1Map={}
        for c in s1:
            s1Map[c]=s1Map.get(c,0)+1
        print(s1Map)
        s2Map={}
        while(r<len(s2)):
           
            while (r<len(s2) and (r-l+1)<=len(s1)):
                s2Map[s2[r]]=s2Map.get(s2[r],0)+1
                r+=1
                
            if(s1Map==s2Map):
                return True
                
            else:
               s2Map[s2[l]]=s2Map.get(s2[l],0)-1
               if s2Map[s2[l]]==0:
                del s2Map[s2[l]]
               l+=1
               
        return False

        
        