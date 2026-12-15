class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        

        n = len(s)
        l = 0
        charSet = set()

        longestLength = 0

        for j in range(n):
            while s[j] in charSet:
                charSet.remove(s[l])
                l+=1
            charSet.add(s[j])
            longestLength = max(longestLength, j-l+1)
        return longestLength