#
# @lc app=leetcode.cn id=79 lang=python3
#
# [79] 单词搜索
#

# @lc code=start
class Solution:
    # 在board[i][j]位置 匹配 word[k]
    # 1.如果匹配
    #   1. 如果长度刚好 => 找到
    #   2. 否则继续匹配：连续 => 在周围匹配 注意将匹配过的标记一下/记得恢复现场
    # 2. 否则失配 继续下一个起点
    def exist(self, board: List[List[str]], word: str) -> bool:
        m, n = len(board), len(board[0])

        def dfs(i, j, k): # 在board[i][j]位置 匹配 word[k]
            if board[i][j] != word[k]: # 失配
                return False

            if k == len(word) - 1: # 匹配到最后一个字符 ok
                return True

            board[i][j] = None # board[i][j]匹配成功，继续在周围找连续的位置
            for x, y in (i - 1, j), (i + 1, j), (i, j -  1), (i, j + 1):
                if 0 <= x < m and 0 <= y < n and dfs(x, y, k + 1):
                    return True

            board[i][j] = word[k]

            return False

        return any(dfs(i, j, 0) for i in range(m) for j in range(n))
# @lc code=end

