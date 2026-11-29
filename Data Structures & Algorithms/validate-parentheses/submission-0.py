class Solution:
    def isValid(self, s: str) -> bool:
        
        brackets = {")":"(","]":"[","}":"{"}
        stack = []
        for brac in s:

            if not stack or brac not in brackets:
                stack.append(brac)
            
            elif stack[-1] == brackets[brac]:
                stack.pop()
            
            
        return False if len(stack) else True
                
