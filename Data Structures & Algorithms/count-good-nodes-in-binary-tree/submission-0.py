# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        def dfs(node, greatest):
            if not node:
                return 0
            
            new_greatest = max(greatest, node.val)
            left = dfs(node.left, new_greatest)
            right = dfs(node.right, new_greatest)

            return int(node.val >= greatest) + left + right

        return dfs(root, float("-inf"))
