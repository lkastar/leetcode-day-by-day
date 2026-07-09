#
# @lc app=leetcode.cn id=739 lang=python3
#
# [739] 每日温度
#

from collections import List

# @lc code=start
class Solution:
    # 找右边更大的元素 单调栈
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        n = len(temperatures)
        ans = [0] * n
        st = [] # 栈里放的是一批“还在等更高温度”的天数下标。

        # st中的元素是单调递减的

        for i, t  in enumerate(temperatures):
            # 栈里存还没找到答案的下标，并且这些下标对应的温度从栈底到栈顶是单调递减的。
            # 当前温度如果更高，就不断弹出栈顶，给这些旧天数填答案。
            while st and t > temperatures[st[-1]]:
                # 弹出的是所有比当前温度低的栈顶元素
                idx = st.pop()
                ans[idx] = i - idx

            st.append(i) # 当前这一天也要等待未来更高温度

        return ans
# @lc code=end

