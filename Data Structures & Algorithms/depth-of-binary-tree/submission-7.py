# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        if not root:
            return 0

        count = 1

        def dfs(node, count):
            if not node:
                return count
            left = right = count
            if node.left:
                left = dfs(node.left, count + 1)
            if node.right:
                right = dfs(node.right, count + 1)

            return max(left, right)

        return dfs(root, count)
            
