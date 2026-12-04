class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        seen = {0:1}
        ans = 0 
        pre = 0 
        for x in nums:
            pre += x 
            diff = pre - k 
            ans += seen.get(diff,0)
            seen[pre] = seen.get(pre,0) + 1
        return ans 
        