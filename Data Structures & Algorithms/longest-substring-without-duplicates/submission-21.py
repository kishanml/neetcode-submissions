class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        
        hashmap = {}
        if len(s) == 1:
            return 1

        max_substring = 0
        for i, ele in enumerate(s):
            if ele in hashmap:
                max_substring = max(max_substring, i - hashmap[ele])
            hashmap[ele] = i
        return  max_substring

        