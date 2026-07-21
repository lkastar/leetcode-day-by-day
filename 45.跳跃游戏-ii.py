#
# @lc app=leetcode.cn id=45 lang=python3
#
# [45] 跳跃游戏 II
#

# @lc code=start
class Solution:
    def jump(self, nums: List[int]) -> int:
        # 建桥过河 0x3f

        ans = 0
        cur_end = 0 # 已建造的桥的终点
        next_end = 0 # 枚举 下一座桥的终点

        for i, x in enumerate(nums[:-1]): # 题目说明 n-1 是终点，建桥到 n 无意义
            # 枚举 可以建造的下一座桥的最大终点
            next_end = max(next_end, i + nums[i])
            # 到达当前终点，无路可走，必须建桥
            if i == cur_end:
                cur_end = next_end # 建桥后最远可以到达 next_end
                ans += 1
        
        return ans

# @lc code=end



