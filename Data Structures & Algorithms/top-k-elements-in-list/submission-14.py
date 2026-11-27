from collections import Counter
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        

        counterDict = Counter(nums)
        n = len(nums)
        freqTable = [[] for _ in range(n+1)]
        for key,v in counterDict.items():
            freqTable[v].append(key)
        # print(freqTable)
        ans = []
        for j in range(n,-1,-1):
            # print(len(ans),ans,k)
            if len(ans)==k:
                break
            if len(freqTable[j]):
                ans.extend(freqTable[j])
           
        return ans
