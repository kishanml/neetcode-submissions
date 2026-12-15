class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        

        hashmap = {}
        l = 0
        longest_substr = 0
        for j,ele in enumerate(s):
            
            if ele in hashmap:
                l = max(l,hashmap[ele]+1)
            
            hashmap[ele] = hashmap.get(ele,0) + 1

            longest_substr = max(longest_substr,j-l+1)
        return longest_substr 
         