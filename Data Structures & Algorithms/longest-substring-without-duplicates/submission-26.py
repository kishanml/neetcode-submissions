class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        
        
        charSet = set()
        l = 0
        max_len = float('-inf')

        for r,ele in enumerate(s):

            while ele in charSet:
                charSet.remove(s[l])
                l+=1


            charSet.add(ele)
            max_len = max(max_len, r-l + 1)
        
        return max_len


        