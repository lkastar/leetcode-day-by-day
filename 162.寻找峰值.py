#
# @lc app=leetcode.cn id=162 lang=python
#
# [162] 寻找峰值
#

# @lc code=start
class Solution(object):
    def findPeakElement(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        n = len(nums)
        left = 1
        right = n - 2

        while left + 1 < right:
            mid = left + (right - left) // 2

            if nums[mid] > 
        
# @lc code=end

