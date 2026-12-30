class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        slow1 = nums[0]
        slow2 = nums[slow1]
        while slow1 != slow2:
            slow1 = nums[slow1]
            slow2 = nums[nums[slow2]]

        fast = 0
        while slow1 != fast:
            slow1 = nums[slow1]
            fast = nums[fast]
        return fast