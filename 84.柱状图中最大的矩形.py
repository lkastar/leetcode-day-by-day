#
# @lc app=leetcode.cn id=84 lang=python3
#
# [84] 柱状图中最大的矩形
#

from typing import List

# @lc code=start
class Solution:
    # 在柱状图中找一个连续区间，让这个区间的「最低柱子高度 × 区间宽度」最大
    # 如果把某根柱子 heights[i] 当作矩形的高度，那么它能扩展的最大范围取决于：
    #   - 左边第一个比它矮的柱子
    #   - 右边第一个比它矮的柱子
    # 矩形范围内所有柱子高度都 >= h,一旦左边或右边遇到比 h 更矮的柱子，就不能继续扩展。

    # 问题本质：对每个柱子，找到它左边第一个更矮的位置和右边第一个更矮的位置。

    # 维护单调栈： 递增，低小顶大
    #   入栈：对于i柱，由于单调栈的性质，此时的栈顶就是它的左边界
    #   出栈: 对于i柱，如果使栈顶出栈，就说明现在的i柱是栈顶的右边界

    # 在此定义下：
    #   如果cur使栈出栈，则:
    #   cur是栈顶的右边界
    #   出栈后的栈顶是原栈顶的左边界

    # 入栈：等右边界
    # 出栈：左右边界都确定，可以结算面积
    def largestRectangleArea(self, heights: List[int]) -> int:
        n = len(heights)
        ans = 0

        st = [-1] # 哨兵：把“左边没有更矮柱子”的情况，也统一成正常公式处理，栈里真正存的是柱子的下标，并且对应高度保持递增趋势

        for i in range(n + 1): # 由于宽度范围是开区间，所以：(-1, n + 1)，这也是用哨兵的原因
            cur_height = heights[i] if i < n else 0

            while st[-1] != -1 and cur_height < heights[st[-1]]: # 保持单调，使高于当前柱子的栈顶出栈
                # 当前柱子不是在结算自己，而是在结算前面比它高、被它挡住的柱子。
                h = heights[st.pop()] # 等到右边界 对于已入栈的柱子 结算
                w = i - st[-1] - 1 # 宽度范围：(st[-1], i)（不包括左右边界
                ans = max(ans, h * w) 

            st.append(i) # 入栈：已有左边界，等右边界

        return ans
        
# @lc code=end

