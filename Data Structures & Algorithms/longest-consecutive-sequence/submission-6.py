class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        l=len(nums)
        s=set(nums)
        d={}
        for i in s:
            if i-1 not in s:
                count=1
                while i+count in s:
                    count+=1

                d[i]=count

        return max(d.values(),default=0)
        