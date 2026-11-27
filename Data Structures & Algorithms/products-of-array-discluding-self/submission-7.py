class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        
        n = len(nums)
        prefix = [1] * n
        left = 1
        for i in range(n):
            prefix[i] = left
            left *= nums[i]
        
        suffix = [1] * n
        right = nums[-1]
        for j in range(n-2,-1,-1):
            suffix[j]=right
            right *= nums[j]
        
        return [a*b for a,b in zip(prefix,suffix)]

