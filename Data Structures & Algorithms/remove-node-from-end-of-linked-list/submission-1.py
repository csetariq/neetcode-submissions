# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        dummy = ListNode(-1, head)
        curr, ahead = dummy, dummy

        i = 0
        while i < n:
            ahead = ahead.next
            i += 1
        
        while ahead.next:
            curr = curr.next
            ahead = ahead.next
        
        curr.next = curr.next.next

        return dummy.next
