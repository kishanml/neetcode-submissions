class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        
        min_length = float('inf')
        n = len(nums)
        for i in range(n):
            curr_sum = 0
            for j in range(i,n):
                curr_sum += nums[j]
                if curr_sum >= target:
                    min_length = min(min_length, j-i+1)
        return 0 if min_length == float('inf') else min_length
