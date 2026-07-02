#
# @lc app=leetcode.cn id=76 lang=python
#
# [76] 最小覆盖子串
#

from collections import defaultdict

# @lc code=start
class Solution(object):
    def minWindow(self, s, t):
        """
        :type s: str
        :type t: str
        :rtype: str
        """
        # defaultdict 比Counter快？
        diff = defaultdict(int) # 窗口每种字母个数（只需要看t）
        for ch in t: # diff[x] = cnt_S[x] - cnt_T[x]
            diff[ch] -= 1
        kinds = len(diff) # t中有kinds中不同的字母

        ans_left, ans_right = -1, len(s)
        ge_cnt = 0 # 记录窗口中有ge_cnt中字母出现次数>=t中相应字母出现的次数
        left = 0

        for right, ch in enumerate(s):
            diff[ch] += 1 # 移入窗口
            if diff[ch] == 0: # 当字母的出现次数一样多时 ==0时才计数 避免重复统计
                ge_cnt += 1

            while ge_cnt == kinds: # 涵盖 所有字母出现次数都是>=
                if right  - left < ans_right - ans_left:
                    ans_left, ans_right = left, right

                x = s[left]

                if diff[x] == 0:
                    # 移出窗口前检查
                    # == 0 出现次数刚好一样
                    # 移出后 窗口内x的出现次数比t少
                    ge_cnt -= 1
                diff[x] -= 1
                left += 1

        return "" if ans_left == -1 else s[ans_left: ans_right + 1]

        
# @lc code=end

print(Solution().minWindow(s="ADOBECODEBANC", t="ABC"))

