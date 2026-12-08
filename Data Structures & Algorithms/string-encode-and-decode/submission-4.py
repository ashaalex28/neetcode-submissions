class Solution:

    def encode(self, strs: List[str]) -> str:
        """delimiter has to be dynamic,length of each string"""
        encodedString=""
        for word in strs:
            encodedString+=str(len(word))+'#'+word
        return encodedString

    """5#Hello5#World"""

    def decode(self, s: str) -> List[str]:
        decodedList=[]
        print(s)
        i=0
        
        while i<len(s):
            j=i
            while(s[j+1]!="#"):
                j+=1
            print(j)
            length=int(s[i:j+1])
            decodedList.append(s[j+2:j+2+length])
            i=j+2+length
            
        return decodedList
