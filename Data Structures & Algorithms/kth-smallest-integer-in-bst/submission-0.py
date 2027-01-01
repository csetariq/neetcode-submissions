# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        
        i = 0
        res = 0
        def inorder(node):
            if not node:
                return
            
            inorder(node.left)

            nonlocal i
            i += 1
            if i == k:
                nonlocal res
                res = node.val
                return
            
            inorder(node.right)

        inorder(root)

        return res
