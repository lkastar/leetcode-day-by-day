#
# @lc app=leetcode.cn id=53 lang=python
#
# [53] 最大子数组和
#

# @lc code=start
# 前缀和
class Solution(object):
    def maxSubArray(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        pre_sum = [0] * (len(nums) + 1)
        for i in range(len(nums)):
            pre_sum[i + 1] = nums[i] + pre_sum[i]

        min_prefix = pre_sum[0]
        ans = nums[0]

        for i, sum in enumerate(pre_sum[1:]): # 一定会有结果，从第2个前缀和开始
            ans = max(ans, sum - min_prefix)
            min_prefix = min(min_prefix, sum)

        return ans
        
# @lc code=end


print(Solution().maxSubArray(nums=[-1]))
