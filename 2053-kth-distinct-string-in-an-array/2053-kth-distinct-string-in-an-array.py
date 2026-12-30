from collections import Counter
class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        seen = Counter(arr)
        for x,y in seen.items():
            if y == 1:
                k-=1
            if k == 0:
                return x 
        return ""

        