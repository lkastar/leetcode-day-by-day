#
# @lc app=leetcode.cn id=2529 lang=python
#
# [2529] 正整数和负整数的最大计数
#

# @lc code=start
class Solution(object):
    
    def lower_bound(self, nums, target):
        left = -1
        right = len(nums)

        while left + 1 < right:
            mid = left + (right - left) // 2
            if nums[mid] < target:
                left = mid
            else:
                right = mid

        return right
    
    def maximumCount(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        neg = self.lower_bound(nums, 0)
        pos = len(nums) - (self.lower_bound(nums, 1))

        return max(pos, neg) 



# @lc code=end

print(Solution().maximumCount([0, 0]))

