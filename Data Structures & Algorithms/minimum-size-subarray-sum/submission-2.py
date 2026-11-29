class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        

        n = len(nums)
        i = 0
        current_sum = 0
        max_subarr_len = 10_001
        for j in range(i,n):
            current_sum += nums[j]
            while current_sum >= target:
                max_subarr_len = min(max_subarr_len, j-i+1)
                current_sum -= nums[i]
                i+=1


        return 0 if max_subarr_len == 10_001 else max_subarr_len
