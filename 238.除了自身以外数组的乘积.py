#
# @lc app=leetcode.cn id=238 lang=python3
#
# [238] 除了自身以外数组的乘积
#

from typing import List

# @lc code=start
class Solution:
    # def productExceptSelf(self, nums: List[int]) -> List[int]:
    #     n = len(nums)

    #     pre = [1] * n # pre[i]: 第i个数前面数的积
    #     for i in range(1, n):
    #         # = 第i - 1个数前面的积 * 第i - 1个数
    #         pre[i] = pre[i - 1] * nums[i - 1]

    #     suf = [1] * n # 第i个数后面数的积
    #     for i in range(n - 2, -1, -1): # 从n-2迭代到0（包括0）
    #         # = 第i + 1个数之前的积 * 第i + 1个数
    #         suf[i] = suf[i + 1] * nums[i + 1]

    #     return [p * s for p ,s in zip(pre, suf)]

    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        ans =[1] * n

        for i in range(1, n):
            ans[i] = ans[i - 1] * nums[i - 1]

        r_sum = 1 # 此时ans已经存放了nums[i]前数的乘积 只需要迭代记录i之后的数的乘积即可
        for i in range(n - 1, -1, -1):
            ans[i] *= r_sum
            r_sum *= nums[i]

        return ans

    
# @lc code=end

