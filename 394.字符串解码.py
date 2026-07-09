#
# @lc app=leetcode.cn id=394 lang=python3
#
# [394] 字符串解码
#

# @lc code=start
class Solution:
    """
    遇到普通字母，就先拼到当前字符串里；
    遇到数字，就记录重复次数，然后去解析后面的字符串；
    遇到 [，说明进入一层新的括号，把外层已有内容和重复次数存起来；
    遇到 ]，说明当前这一层结束，把当前字符串重复，再接回上一层。
    """
    def decodeString(self, s: str) -> str:
        st = []
        cur = ''
        cnt = 0

        for ch in s:
            if ch.isdigit():
                cnt = cnt * 10 + int(ch) # 多位数字
            elif ch == '[':
                # 入栈：进入新的一层，保存当前状态
                st.append((cur, cnt))
                cur = ''
                cnt = 0
            elif ch == ']':
                # 出栈：当前括号结束 弹出上一层状态
                prev, k = st.pop()
                cur = prev + cur * k
            else:
                # 普通字母 直接append
                cur += ch

        return cur
# @lc code=end

