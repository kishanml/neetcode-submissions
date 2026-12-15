class Solution:
    def sortArray(self, nums: List[int]) -> List[int]:
        
        count = {}

        for ele in nums:
            count[ele] = count.get(ele,0) + 1

        index = 0
        min_ele, max_ele = min(nums),max(nums)

        for i in range(min_ele, max_ele +1):

            while count.get(i,0)>0:

                nums[index] = i
                index+=1
                count[i]-=1
        
        return nums

        