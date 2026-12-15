class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        
        store = {}

        for i,ele in  enumerate(nums):
            other_ele = target - ele
            if ele in store:
                return [store[ele], i]
            else:
                store[other_ele] = i