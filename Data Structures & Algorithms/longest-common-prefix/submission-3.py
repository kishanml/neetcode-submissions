class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        
        
        word = strs[-1]

        for i,ele in enumerate(word):

            for s in strs:
                
                if i == len(s) or s[i]!=ele:
                    return word[:i]
        return word
