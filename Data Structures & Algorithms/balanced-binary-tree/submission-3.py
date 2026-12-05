# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:

    def isBalanced(self, root: Optional[TreeNode]) -> bool:

        def height(root):
            if not root:
                return 0
            else:

                l_h = height(root.left)
                r_h = height(root.right)

                if l_h == -1 or r_h == -1:
                    return -1

                if (abs(l_h-r_h) <= 1):
                    return 1+max(l_h,r_h)
                else:
                    return -1

        res = height(root)

        return True if res >= 0 else False


            

