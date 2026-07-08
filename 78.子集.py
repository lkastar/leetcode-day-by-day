#
# @lc app=leetcode.cn id=78 lang=python3
#
# [78] 子集
#

# @lc code=start

# 输入视角：第 i 个数选不选
# class Solution:
#     def subsets(self, nums: List[int]) -> List[List[int]]:
#         n = len(nums)
#         ans = []
#         path = []

#         def dfs(i):
#             if i == n:
#                 ans.append(path.copy())
#                 return
            
#             # 不选
#             dfs(i + 1)

#             # 选
#             path.append(nums[i])
#             dfs(i + 1)
#             path.pop()            
        
#         dfs(0)

#         return ans

# 答案视角： 每个位置的答案选什么
# 由于是子集问题，需要注意顺序
# i：可选候选集合的起始位置
class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        n = len(nums)
        ans = []
        path = []

        def dfs(i):
            ans.append(path.copy())

            if i == n:
                return

            for j in range(i, n): # 起点控制 避免出现重复（子集与组合的区别）
                path.append(nums[j])
                dfs(j + 1) # 当前选了j，后续只能从j + 1开始选
                path.pop()
                           
        
        dfs(0)

        return ans
# @lc code=end

