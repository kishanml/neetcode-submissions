class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        
        n = len(s)

        max_substr = 0
        max_f= 0
        i=0
        counter = {}
        for j in range(n):
            counter[s[j]] = counter.get(s[j],0) + 1
            max_f = max(max_f, counter[s[j]])

            while (j-i+1) - max_f >k:
                counter[s[i]] -=1
                i+=1

            max_substr = max(max_substr, j-i+1)

        return max_substr