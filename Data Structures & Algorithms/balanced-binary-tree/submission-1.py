# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        def recurse(node: Optional[TreeNode]):
            if not node:
                return True, 0

            l_balance, l_height = recurse(node.left)
            r_balance, r_height = recurse(node.right)
            balanced = l_balance and r_balance and abs(l_height - r_height) <= 1
            return balanced, 1 + max(l_height, r_height)

        balanced, height = recurse(root)
        return balanced
