class Solution(object):
    def orangesRotting(self, grid):
        row, col = len(grid), len(grid[0])
        f = 0 
        q = []

        for r in range(row):
            for c in range(col):
                if grid[r][c] == 2:
                    q.append((r, c))
                elif grid[r][c] == 1:
                    f += 1

        direction = [(-1, 0) , (0,-1) , (1,0) , (0,1)]

        t = 0
        while q:
            if f == 0:
                break
            t+= 1
            temp = len(q)
            for i in range(temp):
                r , c = q.pop(0)
                for dr , dc in direction:
                    nr , nc = r +dr , c+dc
                    if -1 in (nr,nc) or nr == row or nc == col or grid[nr][nc] != 1:
                        continue
                    f -= 1
                    grid[nr][nc] = 2
                    q.append((nr, nc))
        return t if f == 0 else -1 
         