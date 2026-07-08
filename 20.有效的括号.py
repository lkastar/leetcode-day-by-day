#
# @lc app=leetcode.cn id=20 lang=python3
#
# [20] 有效的括号
#

# @lc code=start
class Solution:
    def isValid(self, s: str) -> bool:
        # 遇到左括号就入栈，遇到右括号就出栈
        # 如果括号是匹配的，那么从内层向外层都是逐层匹配
        # 遇到右括号，栈顶一定匹配
        MAPPING = {
            ']': '[',
            '}': '{',
            ')': '('
        }

        st = []

        for c in s:
            if c not in MAPPING: # 右括号 入栈
                st.append(c)
            elif not st or st.pop() != MAPPING[c]: # 左括号
                # 1. 如果栈为空 失配 => False
                # 2. 出栈 但是不匹配 => False
                return False

        return not st
        
# @lc code=end
