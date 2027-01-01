class ListNode:
    def __init__(self, key, val):
        self.key = key
        self.val = val
        self.nxt = None
        self.prev = None

class LRUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.table = {}
        self.head = ListNode(-1, -1)
        self.tail = ListNode(-1, -1)
        
        self.head.nxt = self.tail
        self.tail.prev = self.head

    def _remove(self, node):
        node.prev.nxt = node.nxt
        node.nxt.prev = node.prev

        node.nxt = None
        node.prev = None

        del self.table[node.key]

        return node
    
    def _appendleft(self, node):
        node.nxt = self.head.nxt
        node.prev = self.head

        self.head.nxt = node
        node.nxt.prev = node

        self.table[node.key] = node

    def get(self, key: int) -> int:
        if key in self.table:
            node = self.table[key]
            self._appendleft(self._remove(node))

            return node.val
        return -1

    def put(self, key: int, value: int) -> None:
        if key in self.table:
            node = self.table[key]
            node.val = value
            self._appendleft(self._remove(node))
        else:
            node = ListNode(key, value)
            self._appendleft(node)
            if len(self.table) > self.capacity:
                self._remove(self.tail.prev)
