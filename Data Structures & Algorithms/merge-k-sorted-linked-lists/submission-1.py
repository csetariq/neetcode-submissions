# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        minheap = []

        for index, head in enumerate(lists):
            if head:
                heapq.heappush(minheap, (head.val, index, head))
        
        dummy = ListNode(float("inf"))
        curr = dummy

        while minheap:
            _, index, node = heapq.heappop(minheap)

            curr.next = node
            curr = curr.next

            if node.next:
                heapq.heappush(minheap, (node.next.val, index, node.next))
        
        return dummy.next
