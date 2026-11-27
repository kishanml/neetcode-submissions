class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        
        hashmap = {}
        n = len(nums)

        for i in range(n):
            diff = target - nums[i]
            if nums[i] in hashmap:
                return [hashmap[nums[i]],i]
            hashmap[diff] = i
            