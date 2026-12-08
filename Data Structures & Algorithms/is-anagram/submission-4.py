class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        dict={}
        for i in s:
            if i in dict:
                dict[i]+=1
            else: 
                dict[i]=1
        
        for j in t:
            if j in dict:
                dict[j]-=1
            else:
                dict[j]=1
        return(all(value==0 for value in dict.values()))

                  