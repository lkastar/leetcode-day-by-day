#
# @lc app=leetcode.cn id=155 lang=python3
#
# [155] 最小栈
#

from math import inf

# @lc code=start
class MinStack:

    def __init__(self):
        self.st = [(0, inf)] # 每次记录下当前栈顶对应的min

    def push(self, value: int) -> None:
        # 入栈：与上一个栈顶的min做比较
        self.st.append((value, min(value, self.st[-1][1])))

    def pop(self) -> None:
        self.st.pop()

    def top(self) -> int:
        return self.st[-1][0]
        
    def getMin(self) -> int:
        return self.st[-1][1]


# Your MinStack object will be instantiated and called as such:
# obj = MinStack()
# obj.push(value)
# obj.pop()
# param_3 = obj.top()
# param_4 = obj.getMin()
# @lc code=end

