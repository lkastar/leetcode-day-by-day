#
# @lc app=leetcode.cn id=131 lang=python3
#
# [131] 分割回文串
#

# @lc code=start
class Solution:
    # 切割点枚举 + 回文串判断
    # e.g. [a, b, c] 下标表示的是分割点','插入的位置
    def partition(self, s: str) -> List[List[str]]:
        n = len(s)
        ans = []
        path = []

        def dfs(i):
            if i == n:
                ans.append(path.copy())
                return

            for j in range(i, n): 
                # i: 当前子串的起始位置
                # j: 当前这一段子串的结束位置 枚举所有结束点
                t = s[i: j + 1]
                if t == t[::-1]:
                    path.append(t)
                    # i 表示“当前切割起点”，j 表示“当前切割终点”，下一轮起点自然是 j+1。
                    dfs(j + 1)
                    path.pop()

        dfs(0)

        return ans
# @lc code=end

