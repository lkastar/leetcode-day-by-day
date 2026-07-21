#
# @lc app=leetcode.cn id=53 lang=python
#
# [53] 最大子数组和
#

# @lc code=start
# 前缀和
class Solution(object):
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

    
    def maxSubArray(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        # 最大子数组（连续）
        # 对于当前元素x，只有两种选择：
        #   1. 上一个子数组和对 x 是增益 -> 接着
        #   2. 上一个子数组和对 x 是负  -> 自己另起炉灶

        ans = nums[0]
        cur = nums[0] # 记录以当前数结尾的最大子数组和

        for x in nums[1:]:
            cur = max(x, cur + x) # 选择
            ans = max(cur, ans)

        return ans 

# @lc code=end


print(Solution().maxSubArray(nums=[-1]))
