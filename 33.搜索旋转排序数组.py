#
# @lc app=leetcode.cn id=33 lang=python
#
# [33] 搜索旋转排序数组
#

# @lc code=start
class Solution(object):
    def search(self, nums, target):
        """
        :type nums: List[int]
        :type target: int
        :rtype: int
        """
        left = -1
        right = len(nums)

        while left + 1 < right:
            mid = left + (right - left) // 2

            if nums[mid] < target:
                if nums[right + 1] < target:
                    left 
                    


# @lc code=end