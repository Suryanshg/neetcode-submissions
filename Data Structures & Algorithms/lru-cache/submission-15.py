# Node of a Double LL
class Node:
    def __init__(self, key, val, prev = None, nxt = None):
        self.key = key
        self.val = val
        self.prev = prev
        self.nxt = nxt

class LRUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.cache = {} # Stores key -> node of Double LL
        self.left = Node(0, 0)
        self.right = Node(0, 0)
        self.left.nxt, self.right.prev = self.right, self.left

    def remove_node_from_LL(self, node):
        prev, nxt = node.prev, node.nxt
        prev.nxt, nxt.prev = nxt, prev

    def append_node_in_LL(self, node):
        prev, right = self.right.prev, self.right
        prev.nxt = right.prev = node
        node.nxt, node.prev = right, prev

    def get(self, key: int) -> int:
        if key in self.cache:
            node = self.cache[key]
            self.remove_node_from_LL(node)
            self.append_node_in_LL(node)
            return node.val
        return -1


    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            self.remove_node_from_LL(self.cache[key])

        node = Node(key, value)
        self.cache[key] = node
        self.append_node_in_LL(node)
        
        if len(self.cache) > self.capacity:
            lru = self.left.nxt
            self.remove_node_from_LL(lru)
            del self.cache[lru.key]