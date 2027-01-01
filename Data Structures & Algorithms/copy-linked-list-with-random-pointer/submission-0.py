"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        new = {}

        dummy = copy = Node(-1)

        curr = head
        while curr:
            new_node = Node(curr.val)
            copy.next = new_node

            new[curr] = new_node

            copy = copy.next
            curr = curr.next
        
        curr = head
        while curr:
            new_node = new[curr]
            if curr.random:
                new_node.random = new[curr.random]
                
            curr = curr.next
        
        return dummy.next