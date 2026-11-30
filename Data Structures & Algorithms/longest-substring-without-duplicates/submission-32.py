class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        

        n = len(s)
        max_len  = 0
        l = 0

        charSet = set()
        for j in range(n):
            while s[j] in charSet:
                charSet.remove(s[l])
                l+=1
            
            charSet.add(s[j])
            max_len = max(max_len, j-l+1)
        return max_len


        