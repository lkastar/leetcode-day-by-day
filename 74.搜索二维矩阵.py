#
# @lc app=leetcode.cn id=74 lang=python
#
# [74] 搜索二维矩阵
#

# @lc code=start
class Solution(object):
    
    def binSearch(self, nums, target):
        left = -1
        right = len(nums)

        while left + 1 < right:
            mid = left + (right - left) // 2

            if nums[mid] < target:
                left = mid
            else:
                right = mid

        return nums[right]

    def searchMatrix1(self, matrix, target):
        """
        :type matrix: List[List[int]]
        :type target: int
        :rtype: bool
        """
        target_row = None

        for row in matrix:
            if row[0] <= target and row[-1] >= target:
                target_row = row
                break
        
        if target_row == None:
            return False
        
        ans = self.binSearch(target_row, target)

        return ans == target

        

    def searchMatrix(self, matrix, target):
        """
        :type matrix: List[List[int]]
        :type target: int
        :rtype: bool
        """
        m, n = len(matrix), len(matrix[0])
        left = -1
        right = m * n

        # while left + 1 < right:
        #     mid = left + (right - left) // 2
        #     x = matrix[mid // n][mid % n]

        #     if x < target:
        #         left = mid
        #     else:
        #         right = mid
        
        # return right < m * n and matrix[right // n][right % n] == target

        while left + 1 < right:
            mid = left + (right - left) // 2
            x = matrix[mid // n][mid % n]

            if x == target:
                return True

            if x < target:
                left = mid
            else:
                right = mid
        
        return False

# @lc code=end

print(Solution().searchMatrix(matrix=[[1]], target=2))

