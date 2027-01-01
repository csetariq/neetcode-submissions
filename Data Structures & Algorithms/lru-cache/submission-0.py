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
    
    def _appendleft(self, node):
        node.nxt = self.head.nxt
        node.prev = self.head
        self.head.nxt = node
        node.nxt.prev = node

    def get(self, key: int) -> int:
        if key not in self.table:
            return -1
        else:
            node = self.table[key]
            
            self._remove(node)
            self._appendleft(node)

            return node.val
        

    def put(self, key: int, value: int) -> None:
        if key not in self.table:
            if len(self.table) >= self.capacity:
                node_to_delete = self.tail.prev

                self._remove(node_to_delete)
                del self.table[node_to_delete.key]

            node = ListNode(key, value)

            self.table[key] = node
            self._appendleft(node)
        else:
            node = self.table[key]
            node.val = value

            self._remove(node)
            self._appendleft(node)
