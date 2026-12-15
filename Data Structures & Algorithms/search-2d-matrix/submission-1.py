class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        
        def binary_search(arr,target):

            l,r = 0,len(arr)-1
            while l<=r:

                mid = (l+r)//2

                if arr[mid] == target:
                    return True
                elif arr[mid] > target:
                    r = mid-1
                else:
                    l = mid + 1
            return False 


        m = len(matrix)
        n = len(matrix[0])

        for i in range(m):

            if matrix[i][0] <= target <= matrix[i][n-1]:
                return binary_search(matrix[i],target) 
        return False