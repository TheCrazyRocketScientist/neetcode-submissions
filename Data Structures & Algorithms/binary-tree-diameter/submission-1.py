# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    max_d = 0

    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        def height(root):
            if not root:
                return 0
            else:
                l_h = height(root.left)
                r_h = height(root.right)

                self.max_d = max(self.max_d,l_h+r_h)

                return 1+max(l_h,r_h)
        _ = height(root)
        return self.max_d

            