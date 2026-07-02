#
# @lc app=leetcode.cn id=34 lang=python
#
# [34] 在排序数组中查找元素的第一个和最后一个位置
#

# @lc code=start
class Solution(object):

    def lower_bound(self, nums, target):
        # (left, right)
        left = -1
        right = len(nums)

        while left + 1 < right: # 区间刚好没有元素
            mid = left + (right - left) // 2

            # 此处对左右区间的定义：
            #   left: < target
            #   right: >= target
            # -> 只有 right 会=target
            # -> 返回 right 或 left + 1
            if nums[mid] < target:
                left = mid # (mid, right)
            else:
                right = mid # (left, mid)

        return right


    def searchRange(self, nums, target):
        """
        :type nums: List[int]
        :type target: int
        :rtype: List[int]
        """
        start = self.lower_bound(nums, target)

        if start == len(nums) or nums[start] != target: # 判定：left target 不在区间中
            return [-1, -1]
        
        end = self.lower_bound(nums, target + 1) - 1

        return [start, end]
        
# @lc code=end

