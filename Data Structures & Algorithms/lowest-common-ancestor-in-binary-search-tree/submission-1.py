# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:

    def setRoot(self,root,p,q):
        if root:
            if root.val == p.val or root.val == q.val:
                return root
            if p.val < root.val and root.val < q.val :
                return root
            elif p.val < root.val and q.val < root.val:
                return self.setRoot(root.left,p,q)
            else:
                return self.setRoot(root.right,p,q)


    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        if p.val > q.val:
            p,q = q,p
        root = self.setRoot(root,p,q)
        return root


        
        
        
        