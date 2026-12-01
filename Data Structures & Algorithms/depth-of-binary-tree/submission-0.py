# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:

        def recurse(root: Optional[TreeNode], depth:int = 0) -> int:
            if not root:
                return depth
            else:
                depth += 1
                return max(recurse(root.left, depth), recurse(root.right, depth))
                
        return recurse(root, 0)
