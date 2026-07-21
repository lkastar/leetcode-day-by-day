#
# @lc app=leetcode.cn id=55 lang=python3
#
# [55] 跳跃游戏
#

# @lc code=start
class Solution:
    def canJump(self, nums: List[int]) -> bool:
        # 每个元素：从当前位置可以跳跃的最大长度
        # 原题 => 合并区间，最大右边界 > 数组长度 ？

        mx = 0

        # 错误
        # for i, x in enumerate(nums):
        #     dest = i + x
        #     mx = max(dest, mx)

        for i, x in enumerate(nums):
            if i > mx: # 连 i 无法到达
                return False
            dest = i + x
            mx = max(dest, mx)

        return True # 跳完了，肯定可以

# @lc code=end

