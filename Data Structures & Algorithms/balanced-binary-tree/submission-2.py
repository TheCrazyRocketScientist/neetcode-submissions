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
                return (0,True)
            else:
                l_h,res_l = height(root.left)
                r_h,res_r = height(root.right)

                res = res_l and res_r

                if (abs(l_h-r_h) <= 1):
                    res = res and True
                else:
                    res = res and False
                
                curr_h = 1+max(l_h,r_h)
                return (curr_h,res)

        _,res = height(root)
        return res


            

