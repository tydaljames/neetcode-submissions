class Solution:
    def swimInWater(self, grid: List[List[int]]) -> int:
        ROWS = len(grid)
        COLS = len(grid[0])

        heap = [(grid[0][0], 0,0)]
        time = 0
        seen = set()

        while heap:
            weight, row, col = heapq.heappop(heap)

            time = max(weight, time)

            # print((row, col), weight, heap)

            if (row == ROWS - 1 and col == COLS - 1):
                return time
            
            if (row < 0 or row >= ROWS or
                col < 0 or col >= COLS or
                (row, col) in seen):
                continue

            seen.add((row, col))

            if col + 1 < COLS:
                heapq.heappush(heap, (grid[row][col + 1], row, col + 1))
            if row + 1 < ROWS:
                heapq.heappush(heap, (grid[row + 1][col], row + 1, col))
            if col - 1 >= 0:
                heapq.heappush(heap, (grid[row][col - 1], row, col - 1))
            if row - 1 >= 0:
                heapq.heappush(heap, (grid[row - 1][col], row - 1, col))

        return -1



        [0, 1, 2, 3, 4]
        [24,23,22,21,5]
        [12,13,14,15,16]
        [11,17,18,19,20]
        [10,9, 8, 7, 6]

