# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:

        def checkSubtree(a: Optional[TreeNode], b: Optional[TreeNode]) -> bool:
            if not a and not b:
                return True
            elif a and not b or b and not a:
                return False
            elif a and b and a.val != b.val:
                return False

            return checkSubtree(a.left, b.left) and checkSubtree(a.right, b.right)

        if root and not subRoot or subRoot and not root:
            return False
        elif root and subRoot and root.val == subRoot.val:
            passes = checkSubtree(root, subRoot)
            if passes:
                return True
        
        return self.isSubtree(root.right, subRoot) or self.isSubtree(root.left, subRoot)

    