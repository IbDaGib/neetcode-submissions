class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        l = 1
        r = max(piles)
        res = r
        while l <= r:
            m = (l+r) // 2
            tmp = 0
            for i in piles:
                tmp += math.ceil(i/m)
            if tmp <= h:
                res = min(res, m)
                r = m - 1
            else:
                l = m + 1
        return res

