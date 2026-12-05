# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        def grabNodes(root,max_val):
            count = 0
            if root:
                if root.val >= max_val:
                    max_val = root.val
                    count += 1
                count += grabNodes(root.left,max_val)
                count += grabNodes(root.right,max_val)
                return count
            else:
                return 0
        return grabNodes(root,-float('inf'))
         
        