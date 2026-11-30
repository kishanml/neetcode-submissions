class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        

        n = len(s)
        max_len  = 0
        l = 0
        hashmap = {}

        for j in range(n):
            if s[j] in hashmap:
                l = max(l, hashmap[s[j]]+1)
            
            hashmap[s[j]] = j
            max_len = max(max_len, j-l+1)
        return max_len


        