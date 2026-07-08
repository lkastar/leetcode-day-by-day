#
# @lc app=leetcode.cn id=39 lang=python3
#
# [39] 组合总和
#

# @lc code=start
class Solution:
    # 组合型回溯
    # 核心：
    # 1. 每个数可以重复使用
    # 2. 答案不能有重复组合

    # 输入角度：这个数选不选
    def combinationSum(self, candidates: List[int], target: int) -> List[List[int]]:
        n = len(candidates)
        ans = []
        path = []

        def dfs(i, left):
            if left == 0:
                ans.append(path.copy())
                return

            if left < 0 or i == n:
                return

            dfs(i + 1, left) # 不选 直接跳

            path.append(candidates[i])
            dfs(i, left - candidates[i]) # 选，且可以重复选
            path.pop()

        dfs(0, target)

        return ans

    # 答案视角：这个位置选什么
    def combinationSum(self, candidates: List[int], target: int) -> List[List[int]]:
        n = len(candidates)
        ans = []
        path = []

        def dfs(i, left):
            if left == 0:
                ans.append(path.copy())
                return

            for j in range(i, n): # 枚举可选的答案区间 [j, n]
                if candidates[j] <= left:
                    path.append(candidates[j])
                    dfs(j, left - candidates[j]) # 可重复选 传 j
                    path.pop()

        dfs(0, target)

        return ans

# @lc code=end

