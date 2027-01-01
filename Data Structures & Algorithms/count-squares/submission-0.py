class CountSquares:

    def __init__(self):
        self.counter = Counter()

    def add(self, point: list[int]) -> None:
        self.counter[tuple(point)] += 1

    def count(self, point: list[int]) -> int:
        x, y = point

        res = 0
        for (px, py), cnt in self.counter.items():
            if abs(px - x) != abs(py - y) or px == x:
                continue

            res += cnt * self.counter.get((x, py), 0) * self.counter.get((px, y), 0)
        
        return res