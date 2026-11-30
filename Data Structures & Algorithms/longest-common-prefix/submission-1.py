class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:

        n = len(strs)
        any_str = min(strs, key=lambda x: len(x))

        for i, ele in enumerate(any_str):

            for st in strs:

                if i== len(st) or st[i]!=ele:
                    return st[:i]
        return any_str

            