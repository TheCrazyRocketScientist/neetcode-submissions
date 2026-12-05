# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def insertIntoBST(self, root: Optional[TreeNode], val: int) -> Optional[TreeNode]:
        prev = root
        def insertNode(root,val):
            nonlocal prev
            if not root:
                new = TreeNode(val=val)
                if prev.val > val:
                    prev.left = new
                else:
                    prev.right = new
            else:
                prev = root
                if root.val > val:
                    insertNode(root.left,val)
                else:
                    insertNode(root.right,val)

        if not root:
            return TreeNode(val=val)
        insertNode(root,val)
        return root
        