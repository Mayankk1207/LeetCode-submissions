class Solution:
    def firstMatchingIndex(self, s: str) -> int:
        i,j = 0,len(s)-1
        res = float("inf")
        while i<=j:
            if s[i] == s[j]:
                res = min(res,i,j)
            i+=1
            j-=1
        return res if res != float("inf") else -1
         