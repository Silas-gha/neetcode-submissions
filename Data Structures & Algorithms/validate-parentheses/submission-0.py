class Solution:
    def isValid(self, s: str) -> bool:
        info={}
        info[")"]="("
        info["}"]="{"
        info["]"]="["

        stack=[0]*len(s)
        top = -1

        for i in range(len(s)):
            if s[i] in info.values():
                top += 1
                stack[top] = s[i]
                
            else:
                if top == -1:
                    return False
                if info[s[i]] != stack[top]:
                    return False
                top -= 1
        
        if top != -1:
            return False
        return True

