class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        seen = set(nums)
        curr = 0 
        ans = 0 
        len1 = 1 

        for x in seen:
            if x - 1 not in seen:
                curr = x 
                len1 = 1
                while curr + 1 in seen:
                    curr +=1 
                    len1+=1 
            ans = max(ans,len1)
        return ans 
        