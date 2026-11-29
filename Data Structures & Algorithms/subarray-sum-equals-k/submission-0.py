class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        
        
        n = len(nums)
        count = 0
        for i in range(n):

            for j in range(i,n):

                subarr = nums[i:j+1]
                count += (1 if sum(subarr) == k else 0)
        return count
            
