class Solution:
    def isValid(self, s: str) -> bool:
        """traverse and push each bracket into stack if it belongs to corrMap.keys.if c not in corrmap keys and check top of stack.if it is corresponding opening pop else return False"""
        corrMap={'(':')','[':']','{':'}'}
        stack=[]
        for c in s:
            if c in corrMap:
                stack.append(c)
            else:
                if not stack or corrMap[stack.pop()]!=c:
                    return False
                
        return len(stack)==0 
       