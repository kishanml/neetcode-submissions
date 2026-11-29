class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        

        n = len(nums)

        max_subarr_len = 10_001
        for i in range(n):
            for j in range(i,n):
                # print(nums[i:j+1])
                if sum(nums[i:j+1]) >= target:
                    max_subarr_len = min(max_subarr_len, j-i+1)
        return 0 if max_subarr_len == 10_001 else max_subarr_len
