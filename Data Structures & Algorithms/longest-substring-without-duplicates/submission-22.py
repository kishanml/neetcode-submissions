class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        
        hashmap = {}
        if len(s) == 1:
            return 1

        max_substring = 0
        k = 0
        for i, ele in enumerate(s):
            if ele in hashmap:
                k = max(k, hashmap[ele]+1)
            hashmap[ele] = i
            max_substring = max(max_substring, i- k + 1)
        return  max_substring 

        