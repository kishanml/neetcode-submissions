class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        
        count_arr = [0]*26
        for e1 in s:
            count_arr[ord(e1)-97]+=1
        
        for e2 in t:
            count_arr[ord(e2)-97]-=1

        return all(ele ==0 for ele in count_arr)