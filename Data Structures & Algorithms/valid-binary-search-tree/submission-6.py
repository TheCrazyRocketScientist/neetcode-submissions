# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        def validBST(root,lower=-float('inf'),upper=float('inf')):
            if not root:
                return True
            if lower < root.val < upper:
                return (validBST(root=root.left,lower=lower,upper=root.val)) and (validBST(root=root.right,lower=root.val,upper=upper))
            else:
                return False
        return validBST(root=root)

