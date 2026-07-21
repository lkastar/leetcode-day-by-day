#
# @lc app=leetcode.cn id=215 lang=python3
#
# [215] 数组中的第K个最大元素
#

# @lc code=start
class Solution:
    def pertition(self, nums, left ,right):
        i = randint(left, right)
        pivot = nums[i]

        # 区间性质： 
        # [ pivot | <=pivot | 尚未遍历 | >=pivot ]
        #   ^                 ^     ^         ^
        #   left              i     j         right

        nums[i], nums[left] = nums[left], nums[i] # 避免pivot干扰后续交换逻辑

        i, j = left + 1, right # 实际的待划分区间，最左侧是pivot

        while True:
            while i <= j and nums[i] < pivot: # 左侧找第一个不满足 < pivot 的
                i += 1
            while i <= j and nums[j] > pivot: # 右侧找第一个不满足 > pivot 的
                j -= 1

            if i >= j: # 左右都满足区间性质 => 结束
                break

            nums[i], nums[j] = nums[j], nums[i] # 将两侧不满足区间性质的元素交换 保持区间性质

            # 跳过刚刚已交换的，继续往后找下一个
            i += 1
            j -= 1

        # 把 pivot 与 nums[j] 交换，完成划分（partition）
        nums[left], nums[j] = nums[j], nums[left]
        
        # 排序后
        # [ <=pivot | pivot | >=pivot ]
        #               ^
        #               j

        return j

    def findKthLargest(self, nums: List[int], k: int) -> int:
        n = len(nums)
        target_idx = n - k

        left, right = 0, n - 1

        while True:
            i = self.pertition(nums, left, right)
            if i == target_idx:
                return nums[i]
            if i > target_idx: # 找右边区间
                right = i - 1
            else: # 找左边区间
                left = i + 1
# @lc code=end

