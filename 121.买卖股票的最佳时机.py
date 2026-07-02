#
# @lc app=leetcode.cn id=121 lang=python
#
# [121] 买卖股票的最佳时机
#

class Solution1(object):
    def maxProfit(self, prices):
        """
        :type prices: List[int]
        :rtype: int
        """
        # 单调递增栈
        st = []
        ans = 0

        for i, price in enumerate(prices):
            while st and st[-1] > price:
                st.pop()
            st.append(price)
            if len(st) >= 2:
                ans = max(ans, st[-1] - st[0])

        return ans

# @lc code=start
class Solution(object):
    def maxProfit(self, prices):
        """
        :type prices: List[int]
        :rtype: int
        """
        min_price = prices[0] # 到目前为止的的最低价格
        ans = 0

        for price in prices:
            ans = max(ans, price - min_price)
            min_price = min(min_price, price)
        
        return ans

        
# @lc code=end

