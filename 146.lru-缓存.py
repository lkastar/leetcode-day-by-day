#
# @lc app=leetcode.cn id=146 lang=python3
#
# [146] LRU 缓存
#

# @lc code=start
class Node:
    
    def __init__(self, key=0, value=0, prev=None, next=None):
        self.key = key
        self.value = value
        self.prev = prev
        self.next = next

class LRUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.dummy = Node()
        self.dummy.prev = self.dummy
        self.dummy.next = self.dummy
        self.key_to_node = {}

    def _remove(self, x: Node) -> None:
        x.prev.next = x.next
        x.next.prev = x.prev

    def _push_front(self, x: Node) -> Node:
        x.next = self.dummy.next
        x.prev = self.dummy
        x.prev.next = x
        x.next.prev = x

    def _get_node(self, key) -> Node:
        if key not in self.key_to_node:
            return None

        x = self.key_to_node[key]
        self._remove(x)
        self._push_front(x)

        return x


    def get(self, key: int) -> int:
        node = self._get_node(key)
        return node.value if node else -1
        

    def put(self, key: int, value: int) -> None:
        node = self._get_node(key)
        if node:
            node.value = value
            return

        self.key_to_node[key] = node = Node(key, value)
        self._push_front(node)

        if len(self.key_to_node) > self.capacity:
            tail_node = self.dummy.prev
            del self.key_to_node[tail_node.key]
            self._remove(tail_node)

        


# Your LRUCache object will be instantiated and called as such:
# obj = LRUCache(capacity)
# param_1 = obj.get(key)
# obj.put(key,value)
# @lc code=end

