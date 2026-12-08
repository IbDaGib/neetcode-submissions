class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums = set(nums)
        res = 0
        for i in nums:
            if i-1 not in nums: # start
                j = 1
                while i+j in nums:
                    j += 1
                res = max(res, j)
        return res

                