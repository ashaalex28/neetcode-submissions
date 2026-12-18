class Solution:
    def isValid(self, s: str) -> bool:
        """traverse and push each bracket into stack if it belongs to corrMap.keys.if c not in corrmap keys and check top of stack.if it is corresponding opening pop else return False"""
        corrMap={'(':')','[':']','{':'}'}
        stack=[]
        for c in s:
            if c in corrMap:
                stack.append(c)
            else:
                if stack:
                    topElement=stack[-1]
                    if corrMap[topElement]==c:
                        stack.pop()
                    else:
                        return False
                else:
                    return False
        return True if len(stack)==0 else False
       