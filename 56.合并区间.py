#
# @lc app=leetcode.cn id=56 lang=python3
#
# [56] 合并区间
#

from typing import List

# @lc code=start
class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals.sort(key=lambda interval : interval[0]) # 先按左端点排序

        # 如果左端点 > 上一区间右端点 =>  新区间
        # 如果左端点 <= 上一区间右端点 => 合并 新的右端点取max

        ans = []

        for left, right in intervals:
            if not ans or left > ans[-1][1]:
                ans.append([left, right])
            else:
                ans[-1][1] = max(ans[-1][1], right)

        return ans
# @lc code=end

