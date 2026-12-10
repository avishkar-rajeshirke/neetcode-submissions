class Solution:
    def reverseString(self, s: List[str]) -> None:
        """
        Do not return anything, modify s in-place instead.
        """
        t=[0]*len(s)
        for i in range(len(s)):
            t[i]=s[len(s)-1-i]
        
        for i in range(len(s)):
            s[i]=t[i]