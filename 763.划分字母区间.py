#
# @lc app=leetcode.cn id=763 lang=python3
#
# [763] 划分字母区间
#

from typing import List

# @lc code=start
class Solution:
    # 区间合并问题
    def partitionLabels(self, s: str) -> List[int]:
        cnt = {ch: i for i, ch in enumerate(s)} # 统计每个字母出现的最后位置
        ans = []

        start = end = 0

        for i, ch in enumerate(s):
            # 当前区间的最大右端点由区间内字母的最大右端点决定
            # 维护一个end
            end = max(cnt[ch], end) # 更新当前所在区间的最大右端点
            if i == end: # 到达最大的右端点 => 当前区间合并完毕
                ans.append(end - start + 1) # 记录长度
                start = end + 1 # 下一个区间的左端点（不重合）
        
        return ans
# @lc code=end

