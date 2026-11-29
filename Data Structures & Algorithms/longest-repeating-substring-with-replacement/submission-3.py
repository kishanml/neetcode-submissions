class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        
        n = len(s)

        max_substr = 0
        for i in range(n):
            
            max_f = 0
            counter = {}
            for j in range(i,n):
                counter[s[j]] = counter.get(s[j],0) + 1
                substr = s[i:j+1]
                max_f = max(max_f, counter[s[j]])
                if j-i+1 - max_f <=k:
                    max_substr = max(max_substr, j-i+1)

        return max_substr