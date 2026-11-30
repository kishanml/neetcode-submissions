class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        
        n = len(s)

        max_substr = 0
        max_f= 0
        l = 0
        counter = {}
        for j in range(n):
            counter[s[j]] = counter.get(s[j],0) + 1
            max_f = max(max_f, counter[s[j]])
            while (j - l +1) - max_f > k:
                counter[s[l]]-=1
                l+=1

            max_substr = max(max_substr, j-l+1)
        return max_substr