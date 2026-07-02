#
# @lc app=leetcode.cn id=2300 lang=python
#
# [2300] 咒语和药水的成功对数
#

import math

# @lc code=start
class Solution(object):

    def lower_bounds(self, nums, spell, target):
        left = -1
        right = len(nums)

        while left + 1 < right:
            mid = left + (right - left) // 2

            if nums[mid] * spell < target:
                left = mid
            else:
                right = mid

        return right

    def successfulPairs(self, spells, potions, success):
        """
        :type spells: List[int]
        :type potions: List[int]
        :type success: int
        :rtype: List[int]
        """
        potions.sort()
        ans = [(len(potions) - self.lower_bounds(potions, spell, success)) for spell in spells]

        return ans

        
# @lc code=end

