class Solution:
    def isValid(self, s: str) -> bool:
        stack=[]
        d={")":"(","}":"{","]":"["}
        for i in s:
            if i not in d:
                stack.append(i)
            else:
                if not stack:
                    return False
                else:
                    y=stack.pop()
                    if y!=d[i]:
                        return False
        return(not stack)
