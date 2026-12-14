class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        """create a frequency map and track the highest frequency in the string"""

        start,end=0,0
        max_freq=0
        maxlen=0
        freqMap={}
        while end<len(s):
            c=s[end]
            freqMap[c]=freqMap.get(c,0)+1
            if(freqMap[c]>max_freq):
                max_freq=max(max_freq,freqMap[c])
                max_char=c
            currlength=end-start+1
            if(currlength-max_freq<=k):
                maxlen=max(maxlen,currlength)
            else:
                freqMap[s[start]]=freqMap.get(s[start],0)-1
                if max_char==s[start]:
                    max_freq=max_freq-1
                start+=1
            end+=1
        return maxlen

        