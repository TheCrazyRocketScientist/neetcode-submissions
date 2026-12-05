# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def deleteNode(self, root: Optional[TreeNode], key: int) -> Optional[TreeNode]:
        if not root:
            return None
        if root.val == key:
            l_st = root.left
            r_st = root.right
            if not l_st:
                return r_st
            if not r_st:
                return l_st
            root = l_st
            if r_st:
                while root.right:
                    root = root.right
            root.right = r_st
            return l_st
        if root.val > key:
            root.left = self.deleteNode(root.left,key)
        else:
            root.right = self.deleteNode(root.right,key)
        return root

            
            

        