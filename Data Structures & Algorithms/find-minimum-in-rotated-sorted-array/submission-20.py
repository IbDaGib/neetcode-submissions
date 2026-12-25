class Solution:
    def findMin(self, nums: List[int]) -> int:
        l=0
        r=len(nums)-1
        mini = float('inf')
        while l<=r:
            m = (l+r)//2
            if nums[m] <= nums[r]:
                mini = min(mini, nums[m])
                r = m - 1
            else:
                l = m + 1

        return mini