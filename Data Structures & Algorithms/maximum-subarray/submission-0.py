class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        
        n = len(nums)
        current_sum = 0
        max_subarr_sum = nums[0]
        for i in range(n):
            
            if current_sum < 0:
                current_sum = 0
                            
            current_sum += nums[i]
            max_subarr_sum = max(max_subarr_sum, current_sum)

        return max_subarr_sum
