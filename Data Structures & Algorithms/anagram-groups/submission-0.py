class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        """create key thats unique to all words in an anagram group
        create a list that will hold all the words relatated to an anagram

        
        codeindent"""
        grpAnag=defaultdict(list)
        for str in strs:
            #keyList=[0]*26
            keyList=sorted(str)
            """for c in str:
                keyList[ord(c)-ord('a')]+=1"""
            grpAnag[tuple(keyList)].append(str)
        return list(grpAnag.values())
        