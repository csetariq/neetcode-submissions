# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        def isSameTree(p, q):
            if not p and not q:
                return True
            
            if not p or not q:
                return False
            
            if p.val != q.val:
                return False
            
            return isSameTree(p.left, q.left) and isSameTree(p.right, q.right)
        
        q = deque([root])
        while q:
            p = q.popleft()

            if p.val == subRoot.val:
                if isSameTree(p, subRoot):
                    return True
            
            if p.left:
                q.append(p.left)
            if p.right:
                q.append(p.right)
        
        return False
        