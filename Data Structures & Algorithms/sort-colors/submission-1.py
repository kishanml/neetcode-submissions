class Solution:
    def sortColors(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        
        counts = {}
        for ele in nums:
            counts[ele] = 1 + counts.get(ele,0)
        index = 0
        for i in range(3):

            while counts[i]:

                counts[i]-=1
                nums[index] = i
                index+=1