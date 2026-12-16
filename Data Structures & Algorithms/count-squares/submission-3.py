class CountSquares:

    def __init__(self):
        self.rows = defaultdict(lambda: defaultdict(lambda: 0))
        self.cols = defaultdict(lambda: defaultdict(lambda: 0))

    def add(self, point: List[int]) -> None:
        row = point[1]
        col = point[0]

        self.rows[row][col] += 1
        self.cols[col][row] += 1

    def count(self, point: List[int]) -> int:
        row = point[1]
        col = point[0]

        squares = 0

        for c in self.rows[row]:
            for r in self.cols[col]:
                if r == row or c == col:
                    continue

                p3 = self.rows[r][c]
                squares += self.rows[row][c] * self.cols[col][r] * p3

        return squares