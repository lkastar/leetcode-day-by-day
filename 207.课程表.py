#
# @lc app=leetcode.cn id=207 lang=python3
#
# [207] 课程表
#

# @lc code=start
class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        # 本质是判环问题：
        #   标记节点的状态为 未访问、访问中、无环
        #   遍历课程依赖时，如果碰到没有访问过的就顺着下去遍历
        #   如果碰到正在访问的 -> 有环
        #   如果碰到已判断无环的 -> 无环，继续遍历
        
        # 建图 课程 -> [前置课程]
        g = [[] for _ in range(numCourses)]
        for a, b in prerequisites:
            g[b].append(a)

        # 状态：
        # 0 - 未访问
        # 1 - 访问中
        # 2 - 无环
        status = [0] * numCourses

        def dfs(x):
            status[x] = 1

            for y in g[x]:
                if status[y] == 1 \
                    or status[y] == 0 and dfs(y):
                    return True

            status[x] = 2

            return False

        for i, s in enumerate(status):
            if s == 0 and dfs(i):
                return False

        return True
# @lc code=end

