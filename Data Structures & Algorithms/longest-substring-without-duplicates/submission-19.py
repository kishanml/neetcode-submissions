class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        
        hashmap = {}
        max_substring = float('-inf')
        for i, ele in enumerate(s):
            if ele in hashmap:
                max_substring = max(max_substring, i - hashmap[ele])
            hashmap[ele] = i
        return  max_substring

        