class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        

        n = len(s)

        longestLength = float('-inf')
        for i in range(n):
            charSet = set()
            for j in range(i,n):
                if s[j] in charSet:
                    break
                charSet.add(s[j])
            longestLength = max(longestLength, len(charSet))
        return longestLength