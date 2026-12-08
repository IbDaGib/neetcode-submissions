class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums = set(nums)
        res = 0
        for i in nums:
            if i-1 not in nums: # start
                tmp = 0
                j = 0
                while i+j in nums:
                    tmp += 1
                    j += 1
                res = max(res, tmp)
        return res

                