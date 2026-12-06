class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:

        def dfs(node, lower, upper):
            if not node:
                return True

            if not upper > node.val > lower:
                return False
            
            return dfs(node.left, lower, node.val) and dfs(node.right, node.val, upper)

        return dfs(root, -float("inf"), float("inf"))