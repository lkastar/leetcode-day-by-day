#
# @lc app=leetcode.cn id=35 lang=python
#
# [35] 搜索插入位置
#

# @lc code=start
class Solution(object):
    # 开区间
    # def searchInsert(self, nums, target):
    #     """
    #     :type nums: List[int]
    #     :type target: int
    #     :rtype: int
    #     """
    #     left = -1
    #     right = len(nums)

    #     while left + 1 < right:
    #         mid = left + (right - left) // 2

    #         if nums[mid] < target:
    #             left = mid
    #         else:
    #             right = mid
            
    #     return right
    
    # 闭区间：[l, r] 边界可以是答案
    def searchInsert(self, nums, target):
        l, r = 0, len(nums) - 1

        while l <= r: # l == r 时区间依旧合法
            mid = (l + r) // 2

            if nums[mid] < target:
                l = mid + 1
            else:
                r = mid - 1

        return l

        
# @lc code=end

