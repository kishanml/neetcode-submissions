class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        

        stack = []
        n = len(temperatures)
        res = [0]*n

        for i in range(n):

            while stack and temperatures[i] > stack[-1][0]:
                
                stack_val , stack_ind = stack.pop()
                res[stack_ind] = i - stack_ind

            stack.append((temperatures[i],i))
        return res