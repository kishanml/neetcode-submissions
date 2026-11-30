class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:

        n = len(strs)
        any_str = strs[n//2]
        for i, ele in enumerate(any_str):

            for st in strs:

                if i== len(st) or st[i]!=ele:
                    return st[:i]
        return ans_str

            