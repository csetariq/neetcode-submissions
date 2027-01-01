# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from enum import Enum, auto
from hashlib import sha256

class Mode(Enum):
    Compute = auto()
    Match = auto()

class Solution:
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        found = False

        def merklize(node, mode=Mode.Compute, target=""):
            if not node:
                return "#"
            
            left_hash = merklize(node.left, mode, target)
            right_hash = merklize(node.right, mode, target)

            signature = f"{node.val},{left_hash},{right_hash}"
            current_hash = sha256(signature.encode()).hexdigest()

            if mode == Mode.Match:
                if current_hash == target:
                    nonlocal found
                    found = True
            
            return current_hash
        
        merklize(root, Mode.Match, merklize(subRoot))

        return found