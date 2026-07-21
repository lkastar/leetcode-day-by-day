#
# @lc app=leetcode.cn id=121 lang=python3
#
# [121] 买卖股票的最佳时机
#

from math import inf

# @lc code=start
class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # 最大利润： 全局最高价格 - 全局最低价格
        # - 全局最低价格：哨兵 min_price = prices[0 ... i - 1]的最小值
        # - 全局最高价格：枚举

        min_price = prices[0] # 哨兵 
        ans = 0

        for p in prices:
            ans = max(ans, p - min_price) 
            min_price = min(p, min_price)

        return ans
                
        
# @lc code=end

