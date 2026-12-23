from collections import deque

class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        """
        We have a grid, find all collections of 1s mark them as visited and store it in islands, return the number of ISLANDS. O(m * n) to visit the entire grid. 
        """
        ROWS, COLS = len(grid), len(grid[0])
        directions = [(1, 0), (0, 1), (0, -1), (-1, 0)]
        islands = 0
        queue = deque()
        visited = set()

        def bfs(r, c):
            queue.append((r, c))
            visited.add((r, c))
            while queue:
                cr, cc = queue.popleft()
                for dr, dc in directions:
                    nr, nc = dr + cr, cc + dc
                    if 0 <= nr < ROWS and 0 <= nc < COLS and grid[nr][nc] == "1" and (nr, nc) not in visited:
                        queue.append((nr, nc))
                        visited.add((nr, nc))
            
        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == "1" and (r, c) not in visited:
                    islands += 1
                    bfs(r, c)
        return islands
