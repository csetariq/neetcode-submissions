# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        minheap = []

        for index, lst in enumerate(lists):
            if lst:
                heapq.heappush(minheap, (lst.val, index))
        
        head = ListNode(float("inf"))
        curr = head

        while minheap:
            val, index = heapq.heappop(minheap)

            node = lists[index]

            temp = node.next
            node.next = None

            curr.next = node
            curr = curr.next

            lists[index] = temp
            if temp:
                heapq.heappush(minheap, (temp.val, index))
        
        return head.next
