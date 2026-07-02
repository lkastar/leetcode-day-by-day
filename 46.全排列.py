#
# @lc app=leetcode.cn id=46 lang=python3
#
# [46] 全排列
#

# @lc code=start
class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        n = len(nums)
        ans = []
        path = [0] * n # 沿 dfs 路径记录全排列，0 占位

        def dfs(i, s): # 从候选集合 s 中构建 >= i的序列
            if i == n:
                ans.append(path.copy()) # 深拷贝
                return
            for x in s: # 从 s 中枚举填入下一个位置的 x
                path[i] = x
                dfs(i + 1, s - {x}) # 子问题：从剩余未选数字中构建 >= i + 1 的部分

        dfs(0, set(nums))

        return ans

        
# @lc code=end

