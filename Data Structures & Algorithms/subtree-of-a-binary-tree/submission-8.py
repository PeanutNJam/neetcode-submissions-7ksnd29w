class Solution:
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        res = False

        def isSameTree(p, q):
            if not p and not q:
                return True

            if not p or not q:
                return False

            if p.val != q.val:
                return False

            return isSameTree(p.left, q.left) and isSameTree(p.right, q.right)


        def dfs(node, subNode):
            if not node:
                return

            nonlocal res

            if node.val == subNode.val and not res:
                res = isSameTree(node, subNode)

            dfs(node.left, subNode)
            dfs(node.right, subNode)


        dfs(root, subRoot)
        return res


