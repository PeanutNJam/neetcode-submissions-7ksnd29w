# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        res = 0

        def dfs(node, val):
            if not node:
                return val

            nonlocal res

            if node.val >= val:
                val = node.val
                res += 1

            left = dfs(node.left, val)
            right = dfs(node.right, val)

            return val

        dfs(root, -float("inf"))
        return res