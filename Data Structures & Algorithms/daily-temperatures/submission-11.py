class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        s = []
        res = [0] * len(temperatures)
        for i, t in enumerate(temperatures):
            while s and t > s[-1][1]:
                idx, temp = s.pop()
                res[idx] = i-idx
            s.append((i,t))

        return res


