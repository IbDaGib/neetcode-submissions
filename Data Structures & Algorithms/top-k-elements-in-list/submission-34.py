class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        bucket = [[] for _ in range(len(nums)+1)]
        count = Counter(nums)
        res = []
        for i in count:
            bucket[count[i]].append(i)

        for i in reversed(bucket):
            for j in i:
                if len(res) == k:
                    return res
                res.append(j)
        return res