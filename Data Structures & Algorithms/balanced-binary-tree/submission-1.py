# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:

    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        def dfs(node):
            if not node:
                return {"height" : 0, "balanced" : True}
            left,right = dfs(node.left),dfs(node.right)
            balanced = left["balanced"] and right["balanced"] and abs(left["height"]-right["height"]) <= 1
            height = 1+max(left["height"],right["height"])
            return {"height" : height, "balanced" : balanced}
        
        return dfs(root)["balanced"]
