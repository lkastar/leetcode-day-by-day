#
# @lc app=leetcode.cn id=215 lang=python3
#
# [215] 数组中的第K个最大元素
#

from random import randint
from typing import List

# @lc code=start
class Solution:
    def partition(self, nums, left, right):
        i = randint(left, right)
        piv = nums[i]
        nums[i], nums[left] = nums[left], nums[i]

        i, j = left + 1, right

        while True:
            while i <= j and nums[i] < piv:
                i += 1
            while i <= j and nums[j] > piv:
                j -= 1

            if i >= j:
                break

            nums[i], nums[j] = nums[j], nums[i]

            i += 1
            j -= 1
        
        nums[j], nums[left] = nums[left], nums[j]

        return j

    def findKthLargest(self, nums: List[int], k: int) -> int:
        n = len(nums)
        target_idx = n - k
        left, right = 0, n - 1

        while True:
            idx = self.partition(nums, left, right)

            if idx == target_idx:
                return nums[idx]
            
            if idx > target_idx:
                right = idx - 1
            else:
                left = idx + 1


# @lc code=end

