#
# @lc app=leetcode.cn id=54 lang=python3
#
# [54] 螺旋矩阵
#

from typing import List

# @lc code=start
class Solution:
    def spiralOrder(self, matrix: List[List[int]]) -> List[int]:
        # DIRS = (1, 0), (-1, 0), (0, -1), (0, 1) # 上下左右
        DIRS = (0, 1), (1, 0), (0, -1), (-1, 0) # 右下左上 顺时针
        
        m, n = len(matrix), len(matrix[0])
        ans = []
        i = j = 0
        cur_dir = 0 # 初始往右走

        for _ in range(m * n): # 一共走mn步
            ans.append(matrix[i][j])
            matrix[i][j] = None # 已访问过标记

            x, y = i + DIRS[cur_dir][0], j + DIRS[cur_dir][1]

            if x < 0 or x >= m or y < 0 or y >= n or matrix[x][y] is None:
                cur_dir = (cur_dir + 1) % 4 # 右转90度

            i, j = i + DIRS[cur_dir][0], j + DIRS[cur_dir][1]

        return ans
        
        
# @lc code=end

