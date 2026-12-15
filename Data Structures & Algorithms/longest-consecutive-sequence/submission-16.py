class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        

        n = len(nums)
        numSet = set(nums)
        max_cons = float('-inf')
        for ele in nums:
            if ele - 1 not in numSet:
                cur = ele
                count = 0
                while cur + count in numSet:
                    count +=1
                max_cons = max(max_cons, count)
        return max_cons
                