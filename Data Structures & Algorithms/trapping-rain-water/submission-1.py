class Solution:
    def trap(self, height: List[int]) -> int:
        l=len(height)
        if l==0:
            return(0)
        left=[0]*l
        left[0]=height[0]
        for i in range(1,l):
            left[i]=max(left[i-1], height[i])
        
        right=[0]*l
        right[-1]=height[-1]

        for i in range(l-2,-1,-1):
            right[i]=max(right[i+1],height[i])

        sum=0
        for i in range(l):
            sum+=max(0,min(left[i],right[i])-height[i])
        
        return(sum)

        