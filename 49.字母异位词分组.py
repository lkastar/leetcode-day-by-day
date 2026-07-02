#
# @lc app=leetcode.cn id=49 lang=python
#
# [49] 字母异位词分组
#

from collections import defaultdict

# @lc code=start
class Solution(object):
    def groupAnagrams(self, strs):
        """
        :type strs: List[str]
        :rtype: List[List[str]]
        """
        
        d = defaultdict(list)

        for s in strs:
            d[s.sort()].append(s)

        return list(d.values())

# @lc code=end

Solution().groupAnagrams(["eat","tea","tan","ate","nat","bat"])