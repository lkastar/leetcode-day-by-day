#
# @lc app=leetcode.cn id=73 lang=python3
#
# [73] 矩阵置零
#

from typing import List

# @lc code=start
class Solution:
    # space m + n
    # def setZeroes(self, matrix: List[List[int]]) -> None:
    #     """
    #     Do not return anything, modify matrix in-place instead.
    #     """

    #     r_stat = [0 in row for row in matrix]
    #     c_stat = [0 in col for col in zip(*matrix)]

    #     for i, row in enumerate(matrix):
    #         for j, x in enumerate(row):
    #             if r_stat[i] or c_stat[j]:
    #                 matrix[i][j] = 0


    def setZeroes(self, matrix: List[List[int]]) -> None:
        # 以首行/首列作为标记，替代两个额外的状态数组
        m, n = len(matrix), len(matrix[0])
        # 因为首行/首列会被覆盖 所以需要提前记录下状态
        first_row_stat = any(matrix[0][j] == 0 for j in range(n))
        first_col_stat = any(matrix[i][0] == 0 for i in range(m))

        # 登记标记（内部）
        for i in range(1, m):
            for j in range(1, n):
                if not matrix[i][j]:
                    matrix[0][j] = 0
                    matrix[i][0] = 0

        # 根据标记处理内部
        for i in range(1, m):
            for j in range(1, n):
                if not matrix[i][0] or not matrix[0][j]:
                    matrix[i][j] = 0

        # 处理首行首列
        if first_row_stat:
            for j in range(n):
                matrix[0][j] = 0
        if first_col_stat:
            for i in range(m):
                matrix[i][0] = 0

        
# @lc code=end

