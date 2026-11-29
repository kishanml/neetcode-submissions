class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        
        charSet = set()
        max_len = float('-inf')
        count = 0
        for ele in s:
            if ele in charSet:
                charSet = set(ele)
                count = 1
            else:
                charSet.add(ele)
                count+=1
            print(ele, charSet,count)
            max_len = max(max_len, count)
        return max_len

            
        