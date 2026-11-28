class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        

        n = len(nums)
        nums.sort()
        ans = []

        for k in range(n):

            if k>0 and nums[k] == nums[k-1]:
                continue

            i = k+1
            j = n-1

            while i<j:

                cur_sum = nums[k] + nums[i] + nums[j]
                if cur_sum == 0:
                    ans.append([nums[k],nums[i],nums[j]])
                    i+=1
                    j-=1
                    # while nums[i] == nums[i-1] and i<j:
                    #     i+=1
                    
                elif cur_sum > 0:
                    j-=1
                else:
                    i+=1
        return ans
