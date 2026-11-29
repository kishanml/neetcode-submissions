class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        
        
        hashmap = {}
        l = 0
        max_len= 0

        for i,ele in enumerate(s):
            
            if ele in hashmap:
                l = max(i, hashmap[ele]+1)   

            hashmap[ele] = i
            max_len = max(max_len, i-l+1)
        return max_len


        