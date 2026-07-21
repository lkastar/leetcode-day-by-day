#
# @lc app=leetcode.cn id=347 lang=python3
#
# [347] 前 K 个高频元素
#

from collections import Counter

# @lc code=start
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # 统计每个元素出现的次数
        cnt = Counter(nums)
        max_cnt = max(cnt.values())
        # 把出现次数相同的元素放到一个桶中
        bkts = [[] for _ in range(max_cnt + 1)]
        for x, c in cnt.items():
            bkts[c].append(x)
        # 倒序遍历所有桶
        ans = []
        for bkt in reversed(bkts):
            ans += bkt
            if len(ans) == k: # 题目保证答案唯一 -> 一定会出现恰好等于 k 的情况
                return ans
# @lc code=end

