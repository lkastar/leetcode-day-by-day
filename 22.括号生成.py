#
# @lc app=leetcode.cn id=22 lang=python3
#
# [22] 括号生成
#

# @lc code=start
class Solution:
    # 组合问题：选/不选
    # -> 填(/填)
    def generateParenthesis(self, n: int) -> List[str]:
        ans = []
        path = [''] * 2 * n # 固定长度 不用恢复现场

        def dfs(left, right): # left/right当前分别填了多少个  left + right 表示当前位置
            if right == n: # 一共填2n个，右括号填了 n 个表示结束
                ans.append(''.join(path))
                return

            if left < n: # (没用完
                path[left + right] = '('
                dfs(left + 1, right)
            if right < left: # 前面有未匹的(  
                # 任意前缀中，右括号不能比左括号多，否则无效
                path[left + right] = ')'
                dfs(left, right + 1)

        dfs(0, 0)

        return ans

        
# @lc code=end

