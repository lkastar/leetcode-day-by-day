#
# @lc app=leetcode.cn id=189 lang=python3
#
# [189] 轮转数组
#

from typing import List

# @lc code=start
class Solution:
    def rotate(self, nums: List[int], k: int) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        # 负负得正：子数组翻转两次还是自己
        # 假设：nums[0,...,n-k-1;n-k, n-1] = [A;B]
        # 原题 => 知 A + B 求 B + A
        #   A + B -[rev]-> rev(A + B) = rev(B) + rev(A) # 先整体rev
        #         -[rev]-> rev(rev(B)) + rev(rev(A))    # 再rev恢复局部
        #         -------> B + A
        def rev(i, j):
            # 反转从i到j的数字
            while i < j: # [i, j]
                nums[i], nums[j] = nums[j], nums[i]
                i += 1
                j -= 1
            
        n = len(nums)
        k %= n

        rev(0, n - 1)
        rev(0, k - 1)
        rev(k, n - 1)
            

        
# @lc code=end

