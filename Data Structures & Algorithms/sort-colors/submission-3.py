class Solution:
    def sortColors(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        
        colors = {}
        for ele in nums:
            colors[ele] = colors.get(ele,0) + 1
        
        index = 0
        for i in range(3):

            while colors[i]:
                
                colors[i]-=1
                nums[index] = i
                index+=1
        