# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        in_index = {element: index for index, element in enumerate(inorder)}

        i = 0
        def build(l, r):
            nonlocal i
            if i >= len(preorder) or l > r:
                return None

            element = preorder[i]
            i += 1

            node = TreeNode(element)

            element_in_index = in_index[element]

            node.left = build(l, element_in_index - 1)
            node.right = build(element_in_index + 1, r)

            return node
        
        return build(0, len(inorder) - 1)