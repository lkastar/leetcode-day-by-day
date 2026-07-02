#
# @lc app=leetcode.cn id=994 lang=python3
#
# [994] 腐烂的橘子
#

# @lc code=start
class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        # BFS
        m, n = len(grid), len(grid[0])

        # 记录待腐烂的果子数
        fresh = 0
        q = []

        # 记录初始已经腐烂的果子 作为第一轮的起点
        for i, row in enumerate(grid):
            for j, x in enumerate(row):
                if x == 1:
                    fresh += 1
                elif x == 2:
                    q.append((i, j))

        ans = 0
        while q and fresh:
            ans += 1
            cur = q
            q = []

            for x, y in cur: # 每一个腐烂的果子都会影响其周边的果子
                for i, j in (x - 1, y), (x + 1, y), (x, y - 1), (x, y + 1): # 四个方向
                    if 0 <= i < m and 0 <= j < n and grid[i][j] == 1: # 新鲜橘子
                        fresh -= 1
                        grid[i][j] = 2
                        q.append((i, j))
            
        return -1 if fresh else ans
# @lc code=end

