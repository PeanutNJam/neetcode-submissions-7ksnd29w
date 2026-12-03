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
                return (0, True)

            left_ok = right_ok = True
            left_val = right_val = 0

            if node.left:
                left_val, left_ok = dfs(node.left)
            if node.right:
                right_val, right_ok = dfs(node.right)

            if left_ok and right_ok:
                if 0 <= left_val - right_val <= 1 or 0 <= right_val - left_val <= 1:
                    return (1 + max(left_val, right_val), True)
                return (0, False)    

            else:
                return (0, False)

        return dfs(root)[1]

