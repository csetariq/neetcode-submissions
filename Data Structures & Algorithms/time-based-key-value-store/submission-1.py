class TimeMap:

    def __init__(self):
        self.master = defaultdict(list)

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.master[key].append((timestamp, value))

    def get(self, key: str, timestamp: int) -> str:
        if key in self.master:
            vals = self.master[key]
            l, r = 0, len(vals)

            while l < r:
                mid = l + (r - l) // 2

                if vals[mid][0] > timestamp:
                    r = mid
                else:
                    l = mid + 1
            
            return vals[l - 1][1] if l > 0 else ""

        return ""
