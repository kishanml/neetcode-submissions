class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        
        n = len(nums)
        numSet = set(nums)
        max_counter = float('-inf')

        for ele in nums:
            
            # check for possible start
            if ele - 1 not in numSet:
                possible_start = ele
                counter = 1
                while possible_start+counter in numSet:
                    counter+=1
                max_counter = max(max_counter,counter)
        return max_counter
                