class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        start=0
        end=0
        output=0
        while end<len(s):
            if s[end] in s[start:end]:
                start+=1
            else:
                output=max(output,end-start+1)
                end+=1
        return(output)