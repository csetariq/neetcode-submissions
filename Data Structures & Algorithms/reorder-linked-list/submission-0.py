# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        slow, fast = head, head

        while fast.next and fast.next.next:
            slow = slow.next
            fast = fast.next.next
        
        prev, curr = None, slow.next

        slow.next = None

        while curr:
            temp = curr.next
            curr.next = prev
            prev = curr
            curr = temp
        
        forward, reverse = head, prev
        while reverse:
            forward_next = forward.next
            reverse_next = reverse.next

            forward.next = reverse
            forward.next.next = forward_next

            forward = forward_next
            reverse = reverse_next
        