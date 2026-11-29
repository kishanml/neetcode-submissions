class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        
        
        n = len(s)
        max_len = 0

        for i in range(n):
            
            charSet = set()
            for j in range(i,n):
                if s[j] in charSet:
                    break
                charSet.add(s[j])
            
            max_len  = max(max_len, len(charSet))

        return max_len

        