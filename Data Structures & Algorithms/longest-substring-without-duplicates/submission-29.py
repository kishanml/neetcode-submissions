class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        
        
        n = len(s)
        max_len = 0
        charSet = set()
        l = 0
        for i,ele in enumerate(s):
            
            while ele in charSet:
                charSet.remove(s[l])
                l+=1
            charSet.add(ele)
            max_len  = max(max_len, i - l +1)

        return max_len

        