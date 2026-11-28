class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        
        n = len(nums)
        counterDict = {}
        for ele in nums:
            counterDict[ele]  = 1 + counterDict.get(ele,0)

        for k,v in counterDict.items():
            if v > n//2:
                return k