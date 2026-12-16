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

        print("___")
        # for val in self.rows:
        #     print(val)
        # for val in self.cols:
        #     print(val)

        for c in self.rows[row]:
            print("~", c, self.rows[row][c])
            for r in self.cols[col]:
                if r == row or c == col:
                    continue
                print(r, self.cols[col][r])

                # r2 = self.cols[c]
                # c2 = self.rows[r]
                # print(r2, c2)

                p3 = self.rows[r][c]
                print(r, c, p3)
                # for p3 in self.rows[r2]:


                squares += self.rows[row][c] * self.cols[col][r] * p3

                print(squares)

        return squares