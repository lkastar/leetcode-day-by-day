#
# @lc app=leetcode.cn id=53 lang=python
#
# [53] 最大子数组和
#

# @lc code=start
# 前缀和
class Solution(object):
    # 前缀和
    def maxSubArray1(self, nums):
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
    
    # dp
    def maxSubArray(self, nums):
        # 最大连续子数组
        # 对于当前元素cur，有两个选择
        # 1. 接在前面前面的子数组后面
        # 2. 自己作为新的起点

        cur = nums[0] # 以当前元素结尾的最大连续子数组和
        ans = nums[0] # 全局最大子数组和

        for x in nums[1:]:
            cur = max(cur + x, x) # 选择：接在前面 or 重新开始
            ans = max(ans, cur)

        return ans
        
# @lc code=end


print(Solution().maxSubArray(nums=[-1]))
