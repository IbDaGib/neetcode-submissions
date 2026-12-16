class TimeMap:

    def __init__(self):
        self.map = defaultdict(list)
        

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.map[key].append([value, timestamp])
        

    def get(self, key: str, timestamp: int) -> str:
        values = self.map[key]
        l = 0
        r = len(values) - 1
        res = 0
        while l <= r:
            m = (l + r) // 2
            # print(values[m][1])
            if values[m][1] > timestamp:
                r = m - 1
            else:
                res = values[m][0]
                l = m + 1

        return res if res != 0 else ""
        
