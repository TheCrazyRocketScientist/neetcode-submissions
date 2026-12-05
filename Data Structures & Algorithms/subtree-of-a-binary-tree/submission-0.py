# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:

    def isSametree(self,root,other_root):
        if not root or not other_root:
            return not root and not other_root
        if root.val == other_root.val:
            l = self.isSametree(root.left,other_root.left)
            r = self.isSametree(root.right,other_root.right)
            return l and r
        else:
            return False

    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        if not root:
            return False
        if root.val == subRoot.val:
            res = self.isSametree(root,subRoot)
            if res:
                return True
        return self.isSubtree(root.left,subRoot) or self.isSubtree(root.right,subRoot)