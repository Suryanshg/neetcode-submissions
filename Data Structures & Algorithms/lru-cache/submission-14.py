class Node: # Node of a doubly linked list
    def __init__(self, key, val, prev = None, nxt = None):
        self.key = key
        self.val = val
        self.prev = prev
        self.nxt = nxt

class LRUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.cache = {} # Stores key -> LL node
        self.left = Node(0, 0) # Leftmost node, its nxt is LRU
        self.right = Node(0, 0) # Rightmost node, its prev is MRU
        self.left.nxt, self.right.prev = self.right, self.left

    def remove_node(self, node):
        "Removes the node from the Doubly LL."
        prev, nxt = node.prev, node.nxt
        prev.nxt, nxt.prev = nxt, prev

    
    def insert_at_right(self, node):
        "Insert the node at the rightmost position."
        prev, right = self.right.prev, self.right
        prev.nxt = right.prev = node
        node.prev = prev
        node.nxt = right


    def get(self, key: int) -> int:
        if key in self.cache:
            node = self.cache[key]
            self.remove_node(node)
            self.insert_at_right(node)
            return node.val
        return -1 


    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            self.remove_node(self.cache[key])
        
        node = Node(key, value)
        self.cache[key] = node
        self.insert_at_right(node)

        if len(self.cache) > self.capacity:
            lru = self.left.nxt
            self.remove_node(lru)
            del self.cache[lru.key]
        
