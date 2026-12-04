class Solution:
    def subarraysDivByK(self, nums: List[int], k: int) -> int:
        seen = {0:1}
        pre = 0 
        ans = 0 
        for x in nums:
            pre += x 
            m = pre%k
            ans += seen.get(m,0)
            seen[m] = seen.get(m,0) + 1
        return ans 