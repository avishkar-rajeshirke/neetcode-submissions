class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        l=len(nums)
        left=[1,nums[0]]
        for i in range(2,l):
            left.append(nums[i-1]*left[i-1])
        right=[1,nums[l-1]]
        for i in range(l-2,0,-1):
            right.append(nums[i]*right[-1])
        right.reverse()
        return [left[i]*right[i]for i in range(l)]

        


        