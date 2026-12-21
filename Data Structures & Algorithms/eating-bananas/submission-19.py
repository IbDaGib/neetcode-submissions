class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        l = 1
        r = max(piles)
        while l <= r:
            m = (l+r) // 2
            tmp = 0
            for i in piles:
                tmp += math.ceil(i/m)
            if tmp > h:
                l = m + 1
            else:
                r = m - 1
        return l

