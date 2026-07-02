#
# @lc app=leetcode.cn id=208 lang=python3
#
# [208] 实现 Trie (前缀树)
#

# @lc code=start
class Node:
    def __init__(self):
        self.child = {}
        self.end = False

class Trie:

    def __init__(self):
        self.root = Node()

    def insert(self, word: str) -> None:
        cur = self.root

        for c in word:
            if c not in cur.child:
                cur.child[c] = Node()
            cur = cur.child[c]
        cur.end = True

    def _find(self, word):
        # 0 - 不存在
        # 1 - 存在 且为一个词
        # 2 - 存在 且为一个前缀
        cur = self.root

        for c in word:
            if c not in cur.child:
                return 0
            cur = cur.child[c]

        return 1 if cur.end else 2

    def search(self, word: str) -> bool:
        return self._find(word) == 1

    def startsWith(self, prefix: str) -> bool:
        return self._find(prefix) != 0 # 完整的词也是前缀
        


# Your Trie object will be instantiated and called as such:
# obj = Trie()
# obj.insert(word)
# param_2 = obj.search(word)
# param_3 = obj.startsWith(prefix)
# @lc code=end

