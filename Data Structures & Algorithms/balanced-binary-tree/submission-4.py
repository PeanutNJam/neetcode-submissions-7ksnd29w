# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        res = True
        if not root:
            return res
        def dfs(node):
            if not node:
                return 0
            nonlocal res
            
            left = dfs(node.left)
            right = dfs(node.right)

            if res and not abs(left - right) <= 1:
                res = False

            return 1 + max(left, right)
        dfs(root)
        return res

        