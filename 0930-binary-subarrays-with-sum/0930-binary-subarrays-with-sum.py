class Solution:
    def numSubarraysWithSum(self, nums: List[int], goal: int) -> int:
        seen = {0:1}
        pre = 0 
        ans = 0
        for x in nums:
            pre += x 
            diff = pre - goal
            ans += seen.get(diff,0)
            seen[pre] = seen.get(pre,0) + 1 
        return ans


        