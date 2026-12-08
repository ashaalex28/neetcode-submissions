class Solution:
    def isPalindrome(self, s: str) -> bool:
        """Remove spaces and convert to lowerkeep pointer at start and end.check letters at index are same and move them.Do this until they cross each other"""
        s="".join(c.lower() for c in s if c.isalnum())
        l,r=0,len(s)-1
        while(l<=r):
            if s[l]!=s[r]:
                return False
            l+=1
            r-=1
        return True