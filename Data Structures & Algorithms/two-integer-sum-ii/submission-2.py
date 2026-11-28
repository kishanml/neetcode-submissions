class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        

        n = len(numbers)
        i = 0
        j = n -1

        while i<j:

            sumx = numbers[i] + numbers[j] 
            if sumx == target:
                return [i+1,j+1]
            elif sumx > target:
                j-=1
            else:
                i+=1
        