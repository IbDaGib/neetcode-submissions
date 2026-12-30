class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        slow1 = nums[0]
        fast = nums[slow1]
        while slow1 != fast:
            slow1 = nums[slow1]
            fast = nums[nums[fast]]

        slow2 = 0
        while slow1 != slow2:
            slow1 = nums[slow1]
            slow2 = nums[slow2]
        return slow2