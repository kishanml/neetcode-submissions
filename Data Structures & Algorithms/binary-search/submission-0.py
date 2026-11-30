class Solution:
    def search(self, nums: List[int], target: int) -> int:
        

        def search(l,e,target):

            while l<e:
                mid = (l+e)//2

                if nums[mid] == target:
                    return mid

                elif nums[mid] > target:
                    l = mid+1
                else:
                    e = mid-1
            return -1


        lo = 0
        hi = len(nums)
        return search(lo,hi, target)
