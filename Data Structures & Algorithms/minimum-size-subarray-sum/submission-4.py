class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        
        min_length = float('inf')
        n = len(nums)
        l =0
        curr_sum = 0
        for j in range(n):
            curr_sum += nums[j]
            while curr_sum >= target:
                min_length = min(min_length, j-l+1)
                curr_sum -= nums[l]
                l+=1
        return 0 if min_length == float('inf') else min_length
