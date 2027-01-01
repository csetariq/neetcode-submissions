# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        
        i = 0
        stack = [root]
        while stack:
            curr = stack.pop()
            
            while curr:
                stack.append(curr)
                curr = curr.left
            
            if stack:
                curr = stack.pop()
                i += 1
                if i == k:
                    return curr.val
                stack.append(curr.right)
        
        return -1