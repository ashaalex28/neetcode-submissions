class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        """initialise window with 1 character
        expand window with second pointer,add to set to confirm unique.
        calculate length and update max length
        when duplicate found, deboard letter at first pointer. i.e remove from set,increment first pointer and update length"""

        start,end=0,0
        charSet=set()
        maxlen=0
        currlength=0
        while(end<len(s)):
            if s[end] not in charSet:
                charSet.add(s[end])
                currlength=end-start+1
                maxlen=max(maxlen,currlength)
                end+=1
            else:
                charSet.remove(s[start])
                start+=1
        return maxlen


        